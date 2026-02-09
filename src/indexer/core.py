from loguru import logger 
from modules.ethereum import EthereumIndexer
from modules.solana import SolanaIndexer 
from database.connector import get_db_session

def run_indexers(settings):
    db_session = get_db_session(settings["DB_URL"])
    eth_indexer = EthereumIndexer(
        settings["ETH_RPC_URL"], db_session, settings["ETH_START_BLOCK"] 
    )
    sol_indexer = SolanaIndexer(
        settings["SOLANA_RPC_URL"], db_session, settings["SOLANA_START_SLOT"] 
    )

    logger.info("Running Ethereum indexer")
    eth_indexer.run()

    logger.info("Running Solana indexer")
    sol_indexer.run() 