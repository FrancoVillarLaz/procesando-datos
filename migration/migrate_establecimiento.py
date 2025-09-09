import logging
import conexion
import queries
from mysql.connector import Error

def migrate_establecimiento(cursor_old, cursor_new, establecimiento_id):
    """Migra un establecimiento si no ha sido migrado."""
    try:
        # Obtener establecimiento desde la base de datos vieja
        cursor_old.execute(queries.SELECT_ESTABLECIMIENTOS_OLD, (establecimiento_id,))
        establecimientos = cursor_old.fetchall()
        
        if not establecimientos:
            logging.info(f"No se encontró un establecimiento con ID {establecimiento_id}. Saltando.")
            return

        for est in establecimientos:
            # Verificar si el establecimiento ya existe en la base de datos nueva
            cursor_new.execute(queries.SELECT_ESTABLECIMIENTO, (est['cuit'],))
            existing_est = cursor_new.fetchone()

            if existing_est:
                logging.info(f"Establecimiento con ID {establecimiento_id} ya migrado.")
            else:
                establecimiento_data = (
                    est['cuit'],
                    est['domicilio'],
                    est['correo_electronico'],
                    est['fecha_registro'], 
                    'Desconocido', 
                    'Argentina',
                    'Mendoza', 
                    est['razon_social'], 
                    est['telefono']
                )

                cursor_new.execute(queries.INSERT_ESTABLECIMIENTOS, establecimiento_data)
                logging.info(f"Establecimiento migrado: {est['razon_social']} con CUIT {est['cuit']}.")
    except Error as e:
        logging.error(f"Error al migrar establecimiento con ID {establecimiento_id}: {e}")