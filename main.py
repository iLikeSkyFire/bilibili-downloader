# # 导入数据请求模块
# import requests
# # 导入正则表达式模块
# import re
# # 导入json模块
# import json
# # TODO 记得更改你要的url和你自己的cookie
# url = 'https://www.bilibili.com/video/BV1jt421c7yN/'
# cookie = "buvid3=2844B77E-F527-FB05-1DF5-9FDF834AE3E888277infoc; b_nut=1709986388; i-wanna-go-back=-1; b_ut=7; _uuid=6577D687-BED9-9AE2-106A10-551210627F5AC88087infoc; enable_web_push=DISABLE; buvid4=5ED5B3A0-A998-7D47-3815-9AD9A1B27A4989131-024030912-0Fw3r6dKwZLwPoWOl%2F8HuA%3D%3D; CURRENT_FNVAL=4048; rpdid=|(u|Jmkkuukk0J'u~u|ulR~)~; header_theme_version=CLOSE; fingerprint=c27c0b59dd10dcdc4c14701a58f49669; buvid_fp_plain=undefined; buvid_fp=c27c0b59dd10dcdc4c14701a58f49669; LIVE_BUVID=AUTO6217111182462626; FEED_LIVE_VERSION=V_WATCHLATER_PIP_WINDOW3; bp_video_offset_691902317=925084214145056785; DedeUserID=691902317; DedeUserID__ckMd5=ead312019baad7ed; CURRENT_QUALITY=80; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3MTYwNDM3MDgsImlhdCI6MTcxNTc4NDQ0OCwicGx0IjotMX0.Rdjc9F5oiEXSn_GylRWm3s2L-Pn8GYfyQS5IZt_Y3-8; bili_ticket_expires=1716043648; SESSDATA=3d6f944f%2C1731336513%2C491d2%2A51CjD5jp6zedAz4nQallTN_akUjFzg2LzJhdKMiJbI1nnw2bs5sp8Y09F7Jj4PofjUyfsSVlktMkF0aDRLN196dVNTeWh0czllbFZTWDlidWRpcnFnaENSNVVNbGNFMGR5bFBqYkcwalhuVklyUGJLVHJtYXo3TVpaTENqQ21rS0RPbldWTDUzRFp3IIEC; bili_jct=2975523315e5bccfa606ac286df61f36; home_feed_column=4; browser_resolution=1396-639; sid=6gr3y4l0; PVID=4; bp_t_offset_691902317=932475264446758937; b_lsid=5E9C415B_18F86EC150D"
# headers = {
#         # Referer 防盗链 告诉服务器你请求链接是从哪里跳转过来的
#         # "Referer": "https://www.bilibili.com/video/BV1454y187Er/",
#         "Referer": url,
#         # User-Agent 用户代理, 表示浏览器/设备基本身份信息
#         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
#         "Cookie": cookie
# }
# # 发送请求
# response = requests.get(url=url, headers=headers)
# html = response.text
# # print(html)
# # # 解析数据: 提取视频标题
# # title = re.findall('title="(.*?)"', html)[0]
# # print(title)
# # # 提取视频信息
# info = re.findall('window.__playinfo__=(.*?)</script>', html)[0]
# # # info -> json字符串转成json字典
# json_data = json.loads(info)
# # # 提取视频链接
# video_url = json_data['data']['dash']['video']
# print(video_url)
# # # 提取音频链接
# audio_url = json_data['data']['dash']['audio']
# print(audio_url)

"""核心逻辑模块：入口、B站页面解析、并发任务调度（依赖其他模块，不包含独立工具/配置）"""
import re
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any

from config import AUDIO_DIR, MAX_WORKERS
from download.implementations.audio_download import AudioDownload
from download.implementations.video_download import VideoDownload
from utils import get_ua, get_media_html
from spider_tools.login import COOKIE

def parse_bilibili_media(media_url: str, headers: Dict) -> tuple[str | None, List[Dict[str,Any]] | None]:
    """解析B站合集信息（总标题+分P列表）"""
    total_html = get_media_html(media_url, headers)
    print(total_html)
    if not total_html:
        return None, None

    try:
        # 提取合集列表JSON
        media_list_match = re.findall('"availableVideoList":(.*?),"upData"', total_html)
        if not media_list_match:
            print("❌ 未找到合集列表数据")
            return None, None

        media_list_json = json.loads(media_list_match[0])[0]
        # 过滤文件名非法字符（避免保存失败）
        total_title = re.sub(r'[\\/*?:"<>|]', "_", media_list_json["title"])
        part_list = media_list_json["list"]  # 分P信息列表
        print(f"✅ 解析成功：合集《{total_title}》，共{len(part_list)}个分P")
        return total_title, part_list

    except Exception as e:
        print(f"❌ 解析合集失败：{str(e)}")
        return None, None


def main():
    # -------------------------- 1. 基础配置（用户需手动修改） --------------------------
    media_url = "https://www.bilibili.com/video/BV1PfMDzsEyb"  # 目标合集URL
    scheme = "https"
    authority = "www.bilibili.com"
    path = "/video/BV1PfMDzsEyb"
    # cookie = "你的Cookie"  # 替换为自己的B站Cookie（登录后获取）
    headers = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "zh-CN,zh;q=0.9",
        "Cache-Control": "max-age=0",
        # "Cookie": COOKIE, todo 目前的 COOKIE 没用，估计要完成登录操作才可以
        "Upgrade-Insecure-Requests": "1",
        "User-Agent": get_ua()
    }

    # -------------------------- 2. 解析合集信息 --------------------------
    total_title, part_list = parse_bilibili_media(media_url, headers)
    if not total_title or not part_list:
        print("❌ 合集解析失败，程序退出")
        return

    # -------------------------- 3. 并发下载分P --------------------------
    audio_downloader = AudioDownload()
    video_downloader = VideoDownload()
    height = 720
    print(f"\n=== 启动并发下载（最大并发数：{MAX_WORKERS}）===")
    success_count = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # 提交所有分P任务到线程池
        futures = [
            executor.submit(video_downloader.download_single_part, part, media_url, headers, total_title,height)
            for part in part_list
        ]
        # 等待任务完成并统计结果
        for future in as_completed(futures):
            if future.result():
                success_count += 1

    # -------------------------- 4. 输出最终统计 --------------------------
    print(f"\n=== 下载完成 ===")
    print(f"总任务数：{len(part_list)} | 成功数：{success_count} | 失败数：{len(part_list)-success_count}")
    print(f"文件保存路径：{AUDIO_DIR.absolute()}")


if __name__ == "__main__":
    main()
