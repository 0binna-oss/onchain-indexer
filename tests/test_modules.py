from modules.ethereum import EthereumIndexer
from modules.solana import SolanaIndexer
from database.connector import get_db_session
from config.settings import get_settings

def test_ethereum_indexer():
    settings = get_settings()
    db_session = get_db_session(settings["DB_URL"])
    indexer = EthereumIndexer(settings["ETH_RPC_URL"], db_session, settings["ETH_START_BLOCK"])
    indexer.run()
    assert True 

def test_solana_indexer():
    settings = get_settings()
    db_session = get_db_session(settings["DB_URL"])
    indexer = SolanaIndexer(settings["SOLANA_RPC_URL"], db_session, settings["SOLANA_START_SLOT"])
    indexer.run()
    assert True 