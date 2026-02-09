from solana.rpc.api import Client 
from loguru import logger 
from database.models import SolanaBlock 

class SolanaIndexer:
    def __init__(self, rpc_url, db_session, start_slot=0):
        self.client = Client(rpc_url)
        self.db_session = db_session
        self.start_slot = start_slot 

    def run(self):
        latest_slot = self.client.get_slot()["result"]
        logger.info(f"Solana latest slot: {latest_slot}")
        for slot in range(self.start_slot, latest_slot + 1):
            try:
                block = self.client.get_block(slot)
                logger.info(f"Indexing Solana slot {slot}")
                self.store_block(slot, block)
            except Exception as e:
                logger.error(f"Failed to index slot {slot}: {e}")

    
    def store_block(self, slot, block):
        exists = (
            self.db_session.query(SolanaBlock)
            .filter_by(slot=slot)
            .first()
        )
        if exists:
            logger.debug(f"Slot {slot} already indexed.")
            return 
        block_record = SolanaBlock(
            slot=slot,
            block_data=str(block),
        )
        self.db_session.add(block_record)
        self.db_session.commit()
        logger.info(f"Stored Solana slot {slot}") 