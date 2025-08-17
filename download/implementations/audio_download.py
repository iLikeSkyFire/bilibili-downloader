import json
import re
from pathlib import Path

from download.abstractions.i_download import IDownloader
from downloader import download_by_category
from utils import get_media_html, get_media_file_info
from config import AUDIO_DIR



class AudioDownload(IDownloader):
    def __init__(self):
        super().__init__()
        self.save_path = AUDIO_DIR

    def download_single_part(self, part_info: dict, media_url: str, headers: dict, total_title: str) -> bool:
        """并发任务：处理单个分P的音频下载（调用工具和下载器）
        :param total_title:
        :param headers:
        :param media_url:
        :param part_info:
        """
        part_p = part_info.get("p", "未知")  # 分P编号
        part_title = part_info.get("title", "未知标题")
        print(f"\n=== 开始处理 P{part_p}：{part_title} ===")
        try:
            # 1. 构造分P页面URL
            part_url = f"{media_url}?p={part_p}"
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
            media_info = json.loads(media_info_match[0])

            audio_url = media_info["data"]["dash"]["audio"][0]["baseUrl"]  # 取第一个音频源

            # 4. 获取文件信息（大小+分类）
            file_size_bytes, category, size_desc = get_media_file_info(audio_url, headers)
            print(f"📄 文件信息：{size_desc}")

            # 5. 构造保存路径（合集目录/Pxx_标题.mp3）
            save_dir = AUDIO_DIR / total_title
            save_dir.mkdir(parents=True, exist_ok=True)  # 确保分P目录存在
            save_filename = re.sub(r'[\\/*?:"<>|]', "_", f"P{part_p}_{part_title}.mp3")
            save_path = save_dir / save_filename

            # 6. 调用下载器下载
            success = download_by_category(audio_url, headers, save_path, file_size_bytes, category)
            if success:
                print(f"✅ P{part_p} 下载完成：{save_path.name}")
            else:
                print(f"❌ P{part_p} 下载失败")
            return success

        except Exception as e:
            print(f"❌ P{part_p} 处理异常：{str(e)}")
            return False