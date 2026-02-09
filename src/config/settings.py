import os 
from dotenv import load_dotenv

load_dotenv()

def get_settings():
    return {
        "ETH_RPC_URL": os.getenv("ETH_RPC_URL"),
        "SOLANA_RPC_URL": os.getenv("SOLANA_RPC_URL"),
        "DB_URL": os.getenv("DB_URL", "sqlite:///onchain.db"),
        "ETH_START_BLOCK": int(os.getenv("ETH_START_BLOCK", "0")),
        "SOLANA_START_SLOT": int(os.getenv("SOLANA_START_SLOT", "0")), 
    }