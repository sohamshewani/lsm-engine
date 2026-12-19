import os
from typing import TypeVar, cast

T = TypeVar('T')

class FileHandleManager:
    def __init__(self, file_path: str, mode: str):
        self.file_path = file_path
        self.mode = mode
        self.handle = None

    def __enter__(self) -> 'FileHandleManager':
        self.handle = open(self.file_path, self.mode)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.handle.close()
