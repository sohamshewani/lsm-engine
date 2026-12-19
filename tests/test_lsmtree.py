import pytest
from lsm_engine.lsmtree import LSMTree
from lsm_engine.utils import FileHandleManager

@pytest.fixture
def lsm_tree(tmp_path):
    return LSMTree(str(tmp_path))

def test_put_get(lsm_tree):
    lsm_tree.put('key1', 'value1')
    assert lsm_tree.get('key1') == 'value1'

    lsm_tree.put('key2', 'value2')
    assert lsm_tree.get('key2') == 'value2'
