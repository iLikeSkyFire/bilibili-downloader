import json
import re
from pathlib import Path
from typing import List

from download.abstractions.i_download import IDownloader
from downloader import download_by_category
from utils import get_media_html, get_media_file_info
from config import VIDEO_DIR



class VideoDownload(IDownloader):
    def __init__(self):
        super().__init__()
        self.save_path = VIDEO_DIR

    def download_single_part(
            self,
            part_info: dict,
            media_url: str,
            headers: dict,
            total_title: str,
            resolution_height: int=None) -> bool:
        """并发任务：处理单个分P的视频下载（调用工具和下载器）"""
        if resolution_height is None:
            resolution_height = 720
        part_p = part_info.get("p", "未知")  # 分P编号
        part_title = part_info.get("title", "未知标题")
        print(f"\n=== 开始处理 P{part_p}：{part_title} ===")
        try:
            # 1. 构造分P页面URL
            part_url = f"{media_url}?p={part_p}"
            headers["Referer"] = part_url
            # 2. 获取分P页面HTML
            part_html = get_media_html(part_url, headers)
            if not part_html:
                print(f"❌ 跳过P{part_p}：未获取到页面")
                return False

            # 3. 提取媒体直链
            media_info_match = re.findall('window.__playinfo__=(.*?)</script>', part_html)
            if not media_info_match:
                print(f"❌ 跳过P{part_p}：未找到播放信息")
                return False
            media_info_list = json.loads(media_info_match[0])
            video_info_list = media_info_list["data"]["dash"]["video"]
            video_url = ""
            # todo 根据分辨率获取视频
            print(headers)
            print(video_info_list)
            for video_info in video_info_list:
                if video_info["codecs"] == "avc1.640033" and video_info["height"] == resolution_height:
                    video_url = video_info["baseUrl"]


            # # 4. 获取文件信息（大小+分类）
            # file_size_bytes, category, size_desc = get_media_file_info(video_url, headers)
            # print(f"📄 文件信息：{size_desc}")
            #
            # # 5. 构造保存路径（合集目录/Pxx_标题.mp3）
            # save_dir = VIDEO_DIR / total_title
            # save_dir.mkdir(parents=True, exist_ok=True)  # 确保分P目录存在
            # save_filename = re.sub(r'[\\/*?:"<>|]', "_", f"P{part_p}_{part_title}.mp4")
            # save_path = save_dir / save_filename
            #
            # # 6. 调用下载器下载
            # success = download_by_category(video_url, headers, save_path, file_size_bytes, category)
            # if success:
            #     print(f"✅ P{part_p} 下载完成：{save_path.name}")
            # else:
            #     print(f"❌ P{part_p} 下载失败")
            return True

        except Exception as e:
            print(f"❌ P{part_p} 处理异常：{str(e)}")
            return False