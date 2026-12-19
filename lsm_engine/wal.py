import os
from typing import Mapping, Optional, Tuple, TypeVar, cast
from lsm_engine.utils import FileHandleManager

K = TypeVar('K')
V = TypeVar('V')

class WriteAheadLog:
    def __init__(self, root_dir: str):
        self.root_dir = root_dir
        self.log_file = os.path.join(root_dir, 'wal.dat')

    def log(self, key: K, value: V) -> None:
        with FileHandleManager(self.log_file, 'a') as handle:
            handle.write(f'{key},{value}
')
