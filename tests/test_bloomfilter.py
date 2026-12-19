import pytest
from lsm_engine.bloomfilter import BloomFilter

@pytest.fixture
def bloom_filter():
    return BloomFilter(20)

def test_add_might_contain(bloom_filter):
    bloom_filter.add('key1')
    assert bloom_filter.might_contain('key1')
    assert not bloom_filter.might_contain('key2')