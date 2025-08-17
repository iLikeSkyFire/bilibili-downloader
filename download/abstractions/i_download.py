from abc import ABC, abstractmethod
from pathlib import Path


class IDownloader(ABC):
    def __init__(self):
        self.url = ""
        self.save_path = ""

    @abstractmethod
    def download_single_part(
            self,
            **kwargs
    ) -> bool:
        pass