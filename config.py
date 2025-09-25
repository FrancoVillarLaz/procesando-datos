import logging
import sys

DB_CONFIG_OLD = {
    'host': 'localhost',
    'port': 3306,
    'database': 'test_migration',
    'user': 'root',
    'password': '123'
}

DB_CONFIG_NEW = {
    'host': 'localhost',
    'port': 3306,
    'database': 'test_migration',
    'user': 'root',
    'password': '123'
}

LOGGING_CONFIG = {
    'level': logging.INFO,
    'format': '%(asctime)s - %(levelname)s - %(message)s',
    'handlers': [
        logging.FileHandler("migraciones.log", mode='a', encoding='utf-8'),
        logging.StreamHandler(stream=sys.stdout)
    ]
}

def setup_logging():
    """Configura el sistema de registro de eventos."""
    logging.basicConfig(**LOGGING_CONFIG)
    
