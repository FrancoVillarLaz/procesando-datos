#!/usr/bin/env python3
"""
Script principal de migración mejorado
Integra todas las migraciones siguiendo la lógica del proyecto existente
"""

import logging
import sys
from datetime import datetime
import uuid

import conexion
import config

import migration.migrate_establecimiento as estmigration
import migration.migrate_user as usermigration
from migration.migrate_accesses import migrate_accesses
import migration.migrate_operarios as operariosmigration
import migration.migrate_nominas as nominasmigration  
from migration.migrate_polizas import migrate_polizas  # nuevo módulo

def setup_logging():
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    file_handler = logging.FileHandler(f'migration_{timestamp}.log', encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)
    return timestamp

def main():
    timestamp = setup_logging()
    logging.info(f"=== INICIO MIGRACION ({timestamp}) ===")

    # Conexiones
    conn_old = conexion.get_db_connection(config.DB_CONFIG_OLD)
    conn_new = conexion.get_db_connection(config.DB_CONFIG_NEW)

    if not conn_old or not conn_new:
        logging.error("No se pudieron establecer conexiones a las bases de datos")
        sys.exit(1)

    try:
        with conn_old.cursor(dictionary=True) as cursor_old, conn_new.cursor(dictionary=True) as cursor_new:

            # Paso 1: Migrar usuarios y establecimientos
            logging.info("PASO 1: Migrando usuarios y establecimientos...")
            if hasattr(usermigration, 'get_roles') and hasattr(usermigration, 'get_old_users'):
                roles = usermigration.get_roles(cursor_old)
                usuarios = usermigration.get_old_users(cursor_old)
                for usuario in usuarios:
                    est_id = usuario.get('id_establecimiento')
                    if est_id:
                        estmigration.migrate_establecimiento(cursor_old, cursor_new, est_id)
                    usermigration.migrate_user(cursor_old, cursor_new, usuario, roles)

            # Paso 2: Migrar operarios
            logging.info("PASO 2: Migrando operarios...")
            operarios_mapping = operariosmigration.migrate_operarios(cursor_old, cursor_new)

            # Paso 3: Migrar nóminas
            logging.info("PASO 3: Migrando nóminas...")
            nominas_mapping = nominasmigration.migrate_nominas(cursor_old, cursor_new)

            # Paso 4: Migrar accesos
            logging.info("PASO 4: Migrando accesos...")
            access_resumen = migrate_accesses(cursor_old, cursor_new, dry_run=False)
            logging.info(f"✓ Migración de accesos completada: {access_resumen}")

            # Paso 5: Migrar pólizas y nomina_poliza
            logging.info("PASO 5: Migrando pólizas y relaciones con nóminas...")
            migrate_polizas(cursor_old, cursor_new)
            logging.info("✓ Migración de pólizas completada")

            # Commit final
            conn_new.commit()
            logging.info("✓ Todos los cambios committeados")

    except Exception as e:
        logging.error(f"Error durante la migración: {e}")
        if conn_new and conn_new.is_connected():
            conn_new.rollback()
            logging.info("Rollback realizado")
        sys.exit(1)

    finally:
        if conn_old:
            conexion.close_db_connection(conn_old)
        if conn_new:
            conexion.close_db_connection(conn_new)
        logging.info("Conexiones cerradas")
        logging.info("=== FIN MIGRACION ===")

if __name__ == "__main__":
    main()
