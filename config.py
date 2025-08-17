"""配置常量模块：所有可调整参数集中管理，无业务逻辑"""
from pathlib import Path

# -------------------------- 文件大小分类阈值（单位：字节） --------------------------
SMALL_FILE_MAX = 10 * 1024 * 1024    # 小文件：≤10MB
MEDIUM_FILE_MAX = 50 * 1024 * 1024   # 中文件：10MB~50MB；大文件：>50MB

# -------------------------- 网络请求配置 --------------------------
MAX_WORKERS = 3                     # 最大并发数
RANDOM_DELAY_MIN = 0.5              # 随机延迟最小值（秒）
RANDOM_DELAY_MAX = 2                # 随机延迟最大值（秒）
CHUNK_SIZE = 1024 * 1024            # 大文件分块大小（1MB/块）
TIMEOUT_SMALL = 20                  # 小/中文件下载超时（秒）
TIMEOUT_LARGE = 30                  # 大文件下载超时（秒）
TIMEOUT_HEAD = 10                   # 获取文件信息（HEAD请求）超时（秒）

# -------------------------- 路径配置 --------------------------
AUDIO_DIR = Path("resources/audio")  # 音频保存根目录
AUDIO_DIR.mkdir(parents=True, exist_ok=True)  # 确保目录存在
VIDEO_DIR = Path("resources/video")
VIDEO_DIR.mkdir(parents=True, exist_ok=True)