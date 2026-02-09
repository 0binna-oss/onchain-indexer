from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, BigInteger

Base = declarative_base()

class EthereumBlock(Base):
    __tablename__ = "ethereum_blocks"
    id = Column(Integer, primary_key=True)
    block_number = Column(BigInteger, unique=True, index=True)
    block_hash = Column(String(66))
    parent_hash = Column(String(66))
    timestamp = Column(BigInteger)
    tx_count = Column(Integer)

class SolanaBlock(Base):
    __tablename__ = "solana_blocks"
    id = Column(Integer, primary_key=True)
    slot = Column(BigInteger, unique=True, index=True)
    block_data = Column(String) 