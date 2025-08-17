"""下载器模块：实现差异化下载逻辑（小/中文件一次性下载，大文件分块下载）"""
import time
import random
import requests
from pathlib import Path
from config import (
    RANDOM_DELAY_MIN, RANDOM_DELAY_MAX,
    CHUNK_SIZE, TIMEOUT_SMALL, TIMEOUT_LARGE
)


def _add_random_delay() -> None:
    """内部工具：添加随机延迟，避免请求过于频繁（所有下载前调用）"""
    time.sleep(random.uniform(RANDOM_DELAY_MIN, RANDOM_DELAY_MAX))


def download_small_or_medium(
        media_url: str,
        headers: dict,
        save_path: Path) -> bool:
    """下载小/中文件（一次性写入，简单高效）"""
    try:
        _add_random_delay()
        resp = requests.get(media_url, headers=headers, timeout=TIMEOUT_SMALL)
        resp.raise_for_status()

        with open(save_path, "wb") as f:
            f.write(resp.content)
        return True

    except Exception as e:
        print(f"❌ 小/中文件下载失败：{str(e)}")
        return False


def download_large(
        media_url: str,
        headers: dict,
        save_path: Path,
        file_size_bytes: int) -> bool:
    """下载大文件（分块下载+进度显示，避免内存溢出）"""
    downloaded_size = 0  # 已下载字节数（用于计算进度）
    try:
        _add_random_delay()
        resp = requests.get(
            media_url, headers=headers, timeout=TIMEOUT_LARGE, stream=True
        )
        resp.raise_for_status()

        with open(save_path, "wb") as f:
            for chunk in resp.iter_content(chunk_size=CHUNK_SIZE):
                if chunk:
                    f.write(chunk)
                    downloaded_size += len(chunk)
                    # 实时打印下载进度（仅大文件需要）
                    progress = (downloaded_size / file_size_bytes) * 100
                    print(
                        f"📥 大文件进度：{progress:.1f}% "
                        f"({downloaded_size/(1024*1024):.2f} MB / {file_size_bytes/(1024*1024):.2f} MB)",
                        end="\r"
                    )
        print()  # 换行，避免进度条覆盖后续日志
        return True

    except Exception as e:
        print(f"\n❌ 大文件下载失败：{str(e)}")
        # 清理不完整文件
        if save_path.exists():
            save_path.unlink()
        return False


def download_by_category(
    media_url: str, headers: dict, save_path: Path,
    file_size_bytes: int | None, category: str | None
) -> bool:
    """
    按文件分类选择下载方式（对外统一接口，屏蔽内部差异）
    :param save_path:
    :param headers:
    :param media_url:
    :param file_size_bytes: 文件总大小（字节，大文件必填）
    :param category: 文件分类（small/medium/large）
    """
    # 小/中文件：统一用一次性下载
    if category in ("small", "medium"):
        return download_small_or_medium(media_url, headers, save_path)
    # 大文件：分块下载（需确认文件大小）
    elif category == "large" and file_size_bytes:
        return download_large(media_url, headers, save_path, file_size_bytes)
    # 未知分类/大小：用小文件方式尝试
    else:
        print(f"⚠️  未知文件分类，尝试默认方式下载")
        return download_small_or_medium(media_url, headers, save_path)