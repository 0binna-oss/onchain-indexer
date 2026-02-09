from web3 import Web3 
from loguru import logger 
from database.models import EthereumBlock

class EthereumIndexer:
    def __init__(self, rpc_url, db_session, start_block=0):
        self.web3 = Web3(Web3.HTTPProvider(rpc_url))
        self.db_session = db_session
        self.start_block = start_block 

    def run(self):
        latest = self.web3.eth.block_number
        logger.info(f"Ethereum latest block: {latest}")
        for block_num in range(self.start_block, latest + 1):
            try: 
                block = self.web3.eth.get_block(block_num)
                logger.info(f"Indexing Ethereum block {block_num}")
                self.store_block(block) 
            except Exception as e:
                logger.error(f"Failed to index block {block_num}: {e}") 
        
    def store_block(self, block):
        exists = (
            self.db_session.query(EthereumBlock)
            .filter_by(block_number=block.number)
            .first()
        )
        if exists:
            logger.debug(f"Block {block.number} already indexed.")
            return 
        block_record = EthereumBlock(
            block_number=block.number,
            block_hash=block.hash.hex(),
            parent_hash=block.parentHash.hex(),
            timestamp=block.timestamp,
            tx_count=len(block.transactions),
        )
        self.db_session.add(block_record)
        self.db_session.commit()
        logger.info(f"Stored Ethereum block {block.number}")  