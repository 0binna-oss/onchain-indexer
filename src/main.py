from loguru import logger 
from config.settings import get_settings 
from indexer.core import run_indexers 

def main():
    logger.info("Starting Onchain Indexer")
    settings = get_settings()
    run_indexers(settings)

if __name__ == "__main__":
    main() 