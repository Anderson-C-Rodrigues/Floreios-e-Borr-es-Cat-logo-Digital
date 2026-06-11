import psycopg2
from psycopg2.extras import RealDictCursor

from config import Config


def get_connection():
    """Cria conexão com PostgreSQL/Supabase."""
    if Config.DATABASE_URL:
        return psycopg2.connect(
            Config.DATABASE_URL,
            cursor_factory=RealDictCursor
        )

    return psycopg2.connect(
        host=Config.DB_HOST,
        database=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        port=Config.DB_PORT,
        sslmode=Config.DB_SSLMODE,
        cursor_factory=RealDictCursor
    )
