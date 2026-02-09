from database.connector import get_db_session
from config.settings import get_settings 

def test_database_connection():
    settings = get_settings()
    db_session = get_db_session(settings["DB_URL"])
    assert db_session is not None 