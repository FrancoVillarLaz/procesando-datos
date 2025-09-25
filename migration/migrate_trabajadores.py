from datetime import date
import logging
import queries
from mysql.connector import Error

id_mapping = {}

def inncome_type_identificador(trabajador, inncome_type):
    match inncome_type:
        case "Trabajador" if trabajador.get('poliza_particular') == -1:
            inncome_type = "INNCOME"
        case "Trabajador" if trabajador.get('poliza_particular') == 0:
            inncome_type = "POLIZA_PARTICULAR"
        case "Visita":
            inncome_type = "VISITA"
    return inncome_type

def get_all_actividades(cursor):
    """
    Obtiene todos los registros de la tabla 'activities' de la base de datos nueva.
    """
    logging.info("Cargando actividades desde la tabla 'activities'...")
    cursor.execute(queries.SELECT_ALL_ACTIVITIES)
    actividades = cursor.fetchall()
    if not actividades:
        logging.warning("No se encontraron actividades en la base de datos nueva.")
    return actividades

def get_old_trabajadores(cursor):
    """
    Obtiene todos los trabajadores de la tabla 'trabajadores' de la base de datos antigua.
    """
    logging.info("Cargando trabajadores desde la tabla 'trabajadores' antigua...")
    cursor.execute(queries.SELECT_ALL_OLD_TRABAJADORES)
    trabajadores = cursor.fetchall()
    if not trabajadores:
        logging.warning("No se encontraron trabajadores en la base de datos antigua.")
    return trabajadores

def insert_operarios(cursor, operario_data, old_id):
    """Inserta un nuevo registro en la tabla de operarios y guarda el mapeo de IDs."""
    logging.info(f"Insertando operario con documento: {operario_data[1]}")
    cursor.execute(queries.INSERT_OPERARIOS, operario_data)
    new_id = cursor.lastrowid
    id_mapping[new_id] = {"id_antiguo": old_id}
    logging.info(f"Mapeo creado para operario: {old_id} -> {new_id}")
    return new_id

def insert_nomina(cursor, nomina_data, old_id, old_establecimiento_id, old_usuario_id, operario_id):
    """Inserta un nuevo registro en la tabla de nóminas y guarda el mapeo de IDs."""
    try:
        cursor.execute(queries.SELECT_NOMINA_EXISTENTE, (nomina_data[3], nomina_data[6]))
        existing_nomina = cursor.fetchone()

        if existing_nomina:
            if existing_nomina['income_type'] == nomina_data[1]:
                logging.info(f"No se insertará la nómina para el usuario {nomina_data[3]} y operario {nomina_data[6]} porque ya existe un registro con el mismo income_type")
                return existing_nomina['id']
        
        logging.info(f"Insertando nómina para operario con ID: {nomina_data[5]}")
        cursor.execute(queries.INSERT_NOMINA, nomina_data)
        new_id = cursor.lastrowid

        if operario_id in id_mapping:
            id_mapping[operario_id].update({
                "id_nomina_nuevo": new_id,
                "id_establecimiento_antiguo": old_establecimiento_id,
                "id_usuario_antiguo": old_usuario_id,
            })
        else:
            id_mapping[operario_id] = {
                "id_nomina_nuevo": new_id,
                "id_antiguo": old_id,
                "id_establecimiento_antiguo": old_establecimiento_id,
                "id_usuario_antiguo": old_usuario_id,
            }

        logging.info(f"Mapeo creado para nómina: {old_id} -> {new_id}")
        logging.info("Nómina insertada correctamente.")

    except Error as e:
        logging.error(f"Error al insertar nómina para operario con ID {nomina_data[5]}: {e}")

def migrate_trabajadores(cursor_old, cursor_new):
    """
    Función principal para la migración de trabajadores.
    Gestiona la obtención de datos, la transformación y la inserción.
    """
    global id_mapping 
    id_mapping = {} 

    try:
        logging.info("Iniciando migración de trabajadores...")

        trabajadores = get_old_trabajadores(cursor_old)
        actividades = get_all_actividades(cursor_new)

        if not trabajadores:
            logging.info("No hay trabajadores para migrar. Finalizando.")
            return id_mapping

        if not actividades:
            logging.warning("No se encontraron actividades en la base de datos nueva. Finalizando migración.")
            return id_mapping

        logging.info(f"Se encontraron {len(trabajadores)} trabajadores y {len(actividades)} actividades.")
        
        actividad_ids_map = {
            actividad['activity_name']: actividad['id'] for actividad in actividades
        }
        logging.info(f"Mapa de actividades creado correctamente")

        for trabajador in trabajadores:
            documento = trabajador.get('documento')
            operario_id = None
            
            logging.info(f"Verificando existencia de trabajador con documento: {documento}")
            cursor_new.execute(queries.SELECT_TRABAJADOR_BY_DOCUMENTO, (documento,))
            operario_existente = cursor_new.fetchone()
            
            if operario_existente:
                operario_id = operario_existente.get('id')
                logging.info(f"Trabajador con documento {documento} ya existe. ID obtenido: {operario_id}")
            else:
                try:
                    operario_data = (
                        date.today(),
                        None,
                        documento,
                        trabajador.get('tipo_documento', 'DNI'),
                        None,
                        trabajador.get('nombre'),
                        trabajador.get('apellido'),
                        None,
                    )
                    operario_id = insert_operarios(cursor_new, operario_data, trabajador.get('id'))
                except Error as e:
                    logging.error(f"Error al insertar operario con documento {documento}: {e}")
                    continue
            
            if operario_id:
                try:
                    # Preparar datos de la nómina
                    nomina_data = (
                        date.today(),
                        trabajador.get('id_establecimiento'),
                        inncome_type_identificador(trabajador, trabajador.get('tipo_ingreso', 'Trabajador').upper()), # Se utiliza la función para determinar el tipo de ingreso
                        'ACTIVO' if trabajador.get('consumido') == 0 else 'INACTIVO',
                        trabajador.get('id_usuario'),
                        actividad_ids_map.get(trabajador.get('actividad'), actividad_ids_map.get('VISITA')),
                        operario_id,
                    )
                    insert_nomina(
                        cursor_new,
                        nomina_data,
                        trabajador.get('id'),
                        trabajador.get('id_establecimiento'),
                        trabajador.get('id_usuario'),
                        operario_id,
                    )
                except Error as e:
                    logging.error(f"Error al insertar nómina para operario con ID {operario_id}: {e}")
            else:
                logging.warning(f"No se pudo obtener el ID del operario con documento {documento}. No se insertará la nómina.")

        logging.info("Migración de trabajadores finalizada correctamente.")
        return id_mapping  # Se retorna el diccionario 'id_mapping'

    except Error as e:
        logging.error(f"Error general en la migración de trabajadores: {e}")
        return id_mapping
