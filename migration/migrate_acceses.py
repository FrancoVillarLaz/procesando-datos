import logging
import conexion
import queries
from mysql.connector import Error

def migrate_accesses(id_mapping, cursor_old, cursor_new):
    """Migrates data from ingresos_establecimientos_historial to accesses."""
    try:
        logging.info("Iniciando migración de accesos...")

        # 1. Imprimir todo el diccionario id_mapping
        logging.info(f"Contenido completo de id_mapping: {id_mapping}")
        print(f"Contenido completo de id_mapping: {id_mapping}")

        cursor_old.execute(queries.SELECT_ALL_OLD_INGRESOS)
        ingresos = cursor_old.fetchall()

        if not ingresos:
            logging.warning("No se encontraron registros en ingresos_establecimientos_historial. Finalizando migración.")
            return

        for ingreso in ingresos:
            # 2. Comparar el id_nomina con las claves de id_mapping
            id_nomina_actual = ingreso['id_nomina']
            if id_nomina_actual in id_mapping:
                logging.info(f"ID de nómina {id_nomina_actual} encontrado en id_mapping.")
                # Puedes hacer algo aquí si el ID se encuentra
            else:
                logging.warning(f"ID de nómina {id_nomina_actual} NO se encontró en id_mapping. Se saltará este registro.")
                continue  # Salta al siguiente ingreso si el ID no se encuentra

            access_type = 'ENTRADA'
            created_at = ingreso['fecha_hora_entrada']
            
            # El bucle "for id_m in id_mapping:" es innecesario, lo he eliminado para simplificar.
            
            access_data = (
                access_type,
                created_at,
                None,
                id_mapping.get(id_nomina_actual) # Usamos id_nomina_actual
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
                    id_mapping.get(id_nomina_actual) # Usamos el mismo ID de nómina
                )

                cursor_new.execute(queries.INSERT_ACCESS, access_data)
                logging.info(f"Acceso de salida migrado para establecimiento ID {ingreso['id_establecimiento']}.")

        logging.info("Migración de accesos finalizada correctamente.")
        
    except Error as e:
        logging.error(f"Error en la migración de accesos: {e}")
