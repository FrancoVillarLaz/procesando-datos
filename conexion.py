import mysql.connector
from mysql.connector import Error
import logging

def get_db_connection(db_config):
    """Establece una conexión con la base de datos."""
    try:
        logging.info(f"Conectando a la base de datos '{db_config['database']}'...")
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            return connection
    except Error as e:
        logging.error(f"Error al conectar a la base de datos: {e}")
        return None

def close_db_connection(connection):
    """Cierra la conexión a la base de datos."""
    if connection and connection.is_connected():
        connection.close()
        logging.info("Conexión a MySQL cerrada.")