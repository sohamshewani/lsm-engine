from typing import Deque, Mapping, Optional, Tuple, TypeVar, cast
from lsm_engine.utils import FileHandleManager

K = TypeVar('K')

class BloomFilter:
    def __init__(self, bits: int):
        self.bits = bits
        self.filter = [False] * bits

    def add(self, key: K) -> None:
        hash_value = hash(key) % self.bits
        self.filter[hash_value] = True

    def might_contain(self, key: K) -> bool:
        hash_value = hash(key) % self.bits
        return self.filter[hash_value]
