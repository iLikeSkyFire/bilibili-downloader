"""通用工具模块：提供UA生成、文件分类、文件信息获取等通用功能"""
import random
import time

import requests
from fake_useragent import UserAgent
from config import SMALL_FILE_MAX, MEDIUM_FILE_MAX, TIMEOUT_HEAD

# 初始化UserAgent对象，缓存有效期设置为1天（86400秒）
# 避免频繁请求fake_useragent的服务器
ua = UserAgent()

def get_media_html(url: str, headers: dict) -> str | None:
    """获取B站页面HTML（带延迟和异常处理）"""
    try:
        # 复用utils的随机延迟逻辑（避免重复代码）
        import random
        from config import RANDOM_DELAY_MIN, RANDOM_DELAY_MAX
        time.sleep(random.uniform(RANDOM_DELAY_MIN, RANDOM_DELAY_MAX))

        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        return resp.text
    except Exception as e:
        print(f"❌ 获取HTML失败（{url}）：{str(e)}")
        return None


def get_ua() -> str:
    """
    使用fake_useragent生成随机User-Agent
    支持多种浏览器和设备类型，更贴近真实用户请求
    """
    try:
        # 随机生成UA
        return ua.chrome


    except Exception as e:
        # 异常处理：当fake_useragent无法获取数据时，使用备用UA列表
        print(f"⚠️  获取随机UA失败，使用备用列表: {str(e)}")
        fallback_ua = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Chrome) Firefox/127.0",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
        ]
        return random.choice(fallback_ua)


def get_file_size_category(file_size_bytes: int) -> tuple[str, str]:
    """
    根据文件字节大小判断分类（大/中/小）
    :param file_size_bytes: 文件大小（字节）
    :return: (分类名称, 大小描述)，如("small", "8.52 MB (小文件)")
    """
    file_size_mb = file_size_bytes / (1024 * 1024)  # 转换为MB
    if file_size_bytes <= SMALL_FILE_MAX:
        return "small", f"{file_size_mb:.2f} MB (小文件)"
    elif SMALL_FILE_MAX < file_size_bytes <= MEDIUM_FILE_MAX:
        return "medium", f"{file_size_mb:.2f} MB (中文件)"
    else:
        return "large", f"{file_size_mb:.2f} MB (大文件)"


def get_media_file_info(media_url: str, headers: dict) -> tuple[int | None, str | None, str]:
    """
    获取音频文件的大小和分类（仅发HEAD请求，不下载文件）
    :param media_url: 音频直链
    :param headers: 请求头
    :return: (文件大小字节, 分类名称, 大小描述)，失败返回(None, None, 错误描述)
    """
    try:
        # 发送HEAD请求获取响应头（仅获取文件大小，不下载内容）
        head_resp = requests.head(
            media_url, headers=headers, timeout=TIMEOUT_HEAD, allow_redirects=True
        )
        head_resp.raise_for_status()  # 触发HTTP错误（如403、404）

        # 提取Content-Length（部分服务器可能不返回）
        if "Content-Length" not in head_resp.headers:
            return None, None, "未知大小（服务器未返回）"

        file_size_bytes = int(head_resp.headers["Content-Length"])
        category, size_desc = get_file_size_category(file_size_bytes)
        return file_size_bytes, category, size_desc

    except Exception as e:
        return None, None, f"获取失败：{str(e)}"
