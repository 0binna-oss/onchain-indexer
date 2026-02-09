from indexer.core import run_indexers
from config.settings import get_settings

def test_run_indexers():
    settings = get_settings()
    try:
        run_indexers(settings)
        assert True 
    except Exception:
        assert False 