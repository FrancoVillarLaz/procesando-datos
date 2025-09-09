import logging
import conexion
import migration.migrate_establecimiento as EstMigration
import migration.migrate_user as UserMigration
import config
from mysql.connector import Error
import migration.migrate_trabajadores as TrabajadoresMigration

def main():
    """
    Función principal para la migración de datos.
    """
    config.setup_logging()

    conn_old = conexion.get_db_connection(config.DB_CONFIG_OLD)
    conn_new = conexion.get_db_connection(config.DB_CONFIG_NEW)

    if not conn_old or not conn_new:
            logging.error("No se pudieron establecer todas las conexiones.")
            return
    
    try:
            with conn_old.cursor(dictionary=True) as cursor_old, conn_new.cursor(dictionary=True) as cursor_new:
                cursor_new.execute("SET FOREIGN_KEY_CHECKS=0;")
    
                roles = UserMigration.get_roles(cursor_old)
                usuarios = UserMigration.get_old_users(cursor_old)
    
                if usuarios:
                    logging.info(f"Se encontraron {len(usuarios)} usuarios para migrar.")
                    for usuario in usuarios:
                        establecimiento_id = usuario.get('id_establecimiento')
                        if establecimiento_id:
                            EstMigration.migrate_establecimiento(cursor_old, cursor_new, establecimiento_id)
                        
                        UserMigration.migrate_user(cursor_old, cursor_new, usuario, roles)
    
                TrabajadoresMigration.migrate_trabajadores(cursor_old, cursor_new)
    
                # Llamada a la función migrate_accesses
                import migration.migrate_acceses as AccessMigration
                AccessMigration.migrate_accesses(cursor_old, cursor_new)
    
                conn_new.commit()
                
                cursor_new.execute("SET FOREIGN_KEY_CHECKS=1;")
                
                logging.info("\n¡LA ROMPISTE, PAPÁ! La migración se completó con éxito.")
    
    except Error as e:
            logging.error(f"Error durante la migración: {e}")
            if conn_new and conn_new.is_connected():
                conn_new.rollback()
                logging.info("Rollback realizado en la base de datos nueva.")
                
    finally:
            conexion.close_db_connection(conn_old)
            conexion.close_db_connection(conn_new)
if __name__ == "__main__":
    main()