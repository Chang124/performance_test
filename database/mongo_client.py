from mongoengine import connect, disconnect
from urllib.parse import quote_plus
from config.config import DB_NAME, DB_USER, DB_PASS, DB_HOST, DB_PORT
from urllib.parse import quote_plus


def get_mongo_uri():
    """Build Mongo URI cho local DB có auth hoặc không auth"""
    if DB_USER and DB_PASS:
        return (
            f"mongodb://{quote_plus(DB_USER)}:{quote_plus(DB_PASS)}"
            f"@{DB_HOST}:{DB_PORT}/{DB_NAME}?authSource=admin"
        )
    else:
        return f"mongodb://{DB_HOST}:{DB_PORT}/{DB_NAME}"


# Connection
def mongo_local_connection():
    """Ngắt kết nối cũ và connect MongoDB thật"""
    disconnect()
    connect(
        db=DB_NAME,
        host=get_mongo_uri()
    )


def mongo_disconnect():
    disconnect()
