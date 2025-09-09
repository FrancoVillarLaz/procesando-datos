import logging
import conexion
import queries
from mysql.connector import Error

id_mapping = {}

def migrate_accesses(cursor_old, cursor_new):
    """Migrates data from ingresos_establecimientos_historial to accesses."""
    try:
        logging.info("Iniciando migración de accesos...")

        cursor_old.execute(queries.SELECT_ALL_OLD_INGRESOS)
        ingresos = cursor_old.fetchall()

        if not ingresos:
            logging.warning("No se encontraron registros en ingresos_establecimientos_historial. Finalizando migración.")
            return

        for ingreso in ingresos:
                        
            access_type = 'ENTRADA'
            created_at = ingreso['fecha_hora_entrada']
            

            access_data = (
                access_type,
                created_at,
                None,
                id_mapping.get(ingreso['id_nomina'])
            )

            cursor_new.execute(queries.INSERT_ACCESS, access_data)
            logging.info(f"Acceso de entrada migrado para establecimiento ID {ingreso['id_establecimiento']}.")

            if ingreso['fecha_hora_salida'] is not None:
                access_type = 'SALIDA'
                created_at = ingreso['fecha_hora_salida']
                
                access_data = (
                    access_type,
                    created_at,
                    None,
                    id_mapping.get(ingreso['id_establecimiento'])
                )

                cursor_new.execute(queries.INSERT_ACCESS, access_data)
                logging.info(f"Acceso de salida migrado para establecimiento ID {ingreso['id_establecimiento']}.")

        logging.info("Migración de accesos finalizada correctamente.")
        
    except Error as e:
        logging.error(f"Error en la migración de accesos: {e}")

