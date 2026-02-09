from setuptools import setup, find_packages

setup(
    name="onchain-indexer",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "web3",
        "solana",
        "sqlalchmy",
        "python-dotenv",
        "loguru"
    ],
)