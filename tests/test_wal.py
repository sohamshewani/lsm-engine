import pytest
from lsm_engine.wal import WriteAheadLog
from lsm_engine.utils import FileHandleManager

@pytest.fixture
def wal(tmp_path):
    return WriteAheadLog(str(tmp_path))

def test_log(wal):
    wal.log('key1', 'value1')
    wal.log('key2', 'value2')
    with FileHandleManager(wal.log_file, 'r') as handle:
        assert handle.readlines() == ['key1,value1
', 'key2,value2
']