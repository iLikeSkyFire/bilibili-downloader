# import time
#
# # -------------------------- 1. 模拟配置（对应真实场景的参数） --------------------------
# CHUNK_SIZE_MB = 1  # 每次下载的分块大小（单位：MB）
# TOTAL_FILE_SIZE_MB = 50  # 模拟大文件总大小（50MB，超过“大文件”阈值）
# DOWNLOAD_DELAY = 0.2  # 模拟网络延迟（秒），控制进度更新速度，数值越小越快
#
# # 计算核心参数（无需修改）
# CHUNK_SIZE_BYTES = CHUNK_SIZE_MB * 1024 * 1024  # 分块大小转字节
# TOTAL_FILE_SIZE_BYTES = TOTAL_FILE_SIZE_MB * 1024 * 1024  # 总大小转字节
# TOTAL_CHUNKS = TOTAL_FILE_SIZE_MB // CHUNK_SIZE_MB  # 总共需要下载的分块数
#
#
# # -------------------------- 2. 核心：模拟大文件分块下载+进度刷新 --------------------------
# def simulate_large_file_download():
#     print(f"📥 开始模拟大文件下载")
#     print(f"📋 下载参数：总大小 {TOTAL_FILE_SIZE_MB} MB | 分块大小 {CHUNK_SIZE_MB} MB | 共 {TOTAL_CHUNKS} 个分块\n")
#
#     downloaded_size_bytes = 0  # 已下载字节数（初始为0）
#
#     # 模拟“分块下载”循环（对应真实场景的 resp.iter_content()）
#     for chunk_idx in range(1, TOTAL_CHUNKS + 1):
#         # 1. 模拟“下载1个分块”的过程（真实场景是从网络获取数据块）
#         time.sleep(DOWNLOAD_DELAY)  # 模拟网络耗时，让进度变化肉眼可见
#         downloaded_size_bytes += CHUNK_SIZE_BYTES  # 累加已下载大小
#
#         # 2. 计算下载进度（百分比 + 已下载/总大小）
#         progress_percent = (downloaded_size_bytes / TOTAL_FILE_SIZE_BYTES) * 100  # 进度百分比
#         downloaded_size_mb = downloaded_size_bytes / (1024 * 1024)  # 已下载大小转MB
#
#         # 3. 动态刷新打印进度（关键是 end="\r"，让光标回到行首覆盖旧内容）
#         print(
#             f"\r📥 下载进度：{progress_percent:.1f}% "
#             f"({downloaded_size_mb:.2f} MB / {TOTAL_FILE_SIZE_MB:.2f} MB) "
#             f"[分块 {chunk_idx}/{TOTAL_CHUNKS}]",
#             end=""  # 不换行，下一次打印时覆盖当前行
#         )
#
#     # 4. 下载完成：换行（避免后续内容与进度行重叠）
#     print("\n")
#
#
# # -------------------------- 3. 运行入口 --------------------------
# if __name__ == "__main__":
#     simulate_large_file_download()
#     # 下载完成后的提示
#     print(f"✅ 模拟下载完成！")
#     print(f"📊 最终结果：文件已保存至「./resources/audio/模拟大文件.mp3」")
#     print(f"📏 实际下载大小：{TOTAL_FILE_SIZE_MB} MB（与总大小一致）")
#
#
#
#

