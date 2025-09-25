"""
Migración de datos desde ingresos_establecimientos hacia nominas
Requiere que los operarios ya hayan sido migrados
"""

import logging
from datetime import date
from mysql.connector import Error

# Queries específicas para esta migración
SELECT_INGRESOS_ESTABLECIMIENTOS = """
    SELECT 
        ie.id,
        ie.id_establecimiento,
        ie.tipo_ingreso,
        ie.documento,
        ie.tipo_documento,
        ie.id_usuario,
        ie.fecha_compra,
        ie.producto_id,
        ie.poliza_particular,
        ie.consumido,
        ie.actividad
    FROM ingresos_establecimientos ie
    ORDER BY ie.id
"""

SELECT_OPERARIO_BY_DOCUMENTO = """
    SELECT id FROM operarios 
    WHERE document_number = %s AND document_type = %s
"""

SELECT_NOMINA_EXISTENTE = """
    SELECT id FROM nominas
    WHERE operario_id = %s AND district_id = %s AND user_id = %s
"""

SELECT_ACTIVITY_BY_NAME = """
    SELECT id FROM activities WHERE activity_name = %s
"""

SELECT_ALL_ACTIVITIES = """
    SELECT id, activity_name FROM activities
"""

INSERT_NOMINA = """
    INSERT INTO nominas (
        created_at, district_id, income_type, status, 
        user_id, activity_id, operario_id
    ) VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

def map_document_type(tipo_documento):
    """Mapea el tipo de documento al enum de la tabla destino"""
    mapping = {
        'DNI': 'DNI',
        'CUIL': 'CUIL', 
        'CUIT': 'CUIT',
        'CEDULA': 'CEDULA',
        'PASAPORTE': 'PASAPORTE'
    }
    return mapping.get(tipo_documento, 'DNI')

def map_income_type(tipo_ingreso, poliza_particular=None):
    """
    Mapea el tipo de ingreso siguiendo la lógica del proyecto original
    """
    if tipo_ingreso.upper() == 'TRABAJADOR':
        if poliza_particular == 1:
            return 'POLIZA_PARTICULAR'
        else:
            return 'INNCOME'
    elif tipo_ingreso.upper() == 'VISITA':
        return 'VISITA'
    elif tipo_ingreso.upper() == 'EMPRESA':
        return 'EMPRESA'
    else:
        # Mapeo directo para otros casos
        mapping = {
            'INNCOME': 'INNCOME',
            'POLIZA_PARTICULAR': 'POLIZA_PARTICULAR',
            'VISITA': 'VISITA',
            'EMPRESA': 'EMPRESA'
        }
        return mapping.get(tipo_ingreso.upper(), 'VISITA')

def get_status_from_consumido(consumido):
    """
    Determina el status basado en el campo consumido
    """
    if consumido == 0:
        return 'ACTIVO'
    else:
        return 'INACTIVO'

def get_activities_mapping(cursor_new):
    """
    Obtiene el mapeo de actividades: nombre -> id
    """
    logging.info("Cargando mapeo de actividades...")
    
    try:
        cursor_new.execute(SELECT_ALL_ACTIVITIES)
        activities = cursor_new.fetchall()
        
        activities_map = {}
        for activity in activities:
            activities_map[activity['activity_name']] = activity['id']
        
        logging.info(f"Cargadas {len(activities_map)} actividades")
        return activities_map
        
    except Error as e:
        logging.error(f"Error cargando actividades: {e}")
        return {}

def get_activity_id(cursor_new, activities_map, actividad_name, producto_id=None):
    """
    Obtiene el ID de la actividad, usando varios criterios de fallback
    """
    # Prioridad 1: Por nombre de actividad
    if actividad_name and actividad_name in activities_map:
        return activities_map[actividad_name]
    
    # Prioridad 2: Por producto_id (si existe una relación)
    if producto_id:
        # Aquí podrías implementar lógica específica según tu esquema
        # Por ahora usamos actividad por defecto
        pass
    
    # Prioridad 3: Actividad por defecto
    default_activity = activities_map.get('VISITA', None)
    if not default_activity and activities_map:
        # Si no existe 'VISITA', usar la primera actividad disponible
        default_activity = list(activities_map.values())[0]
    
    return default_activity

def get_operario_id(cursor_new, documento, tipo_documento):
    """
    Obtiene el ID del operario basado en documento y tipo
    """
    document_type = map_document_type(tipo_documento)
    
    try:
        cursor_new.execute(SELECT_OPERARIO_BY_DOCUMENTO, (documento, document_type))
        result = cursor_new.fetchone()
        
        if result:
            return result['id']
        else:
            logging.warning(f"No se encontró operario con documento {documento} tipo {document_type}")
            return None
            
    except Error as e:
        logging.error(f"Error buscando operario {documento}: {e}")
        return None

def nomina_exists(cursor_new, operario_id, district_id, user_id):
    """
    Verifica si ya existe una nómina para los parámetros dados
    """
    try:
        cursor_new.execute(SELECT_NOMINA_EXISTENTE, (operario_id, district_id, user_id))
        result = cursor_new.fetchone()
        return result is not None
        
    except Error as e:
        logging.error(f"Error verificando existencia de nómina: {e}")
        return False

def insert_nomina(cursor_new, nomina_data):
    """
    Inserta una nueva nómina
    """
    try:
        cursor_new.execute(INSERT_NOMINA, nomina_data)
        new_id = cursor_new.lastrowid
        return new_id
        
    except Error as e:
        logging.error(f"Error insertando nómina: {e}")
        raise

def migrate_nominas(cursor_old, cursor_new):
    """
    Función principal para migrar nóminas
    Retorna un diccionario con mapeo de IDs antiguos a nuevos
    """
    logging.info("=== INICIANDO MIGRACIÓN DE NÓMINAS ===")
    
    # Diccionario para mapear ID antiguo -> ID nuevo de nómina
    nominas_mapping = {}
    
    try:
        # Cargar mapeo de actividades
        activities_map = get_activities_mapping(cursor_new)
        
        if not activities_map:
            logging.error("No se pudieron cargar las actividades. Abortando migración.")
            return nominas_mapping
        
        # Obtener todos los registros de ingresos_establecimientos
        logging.info("Obteniendo registros de ingresos_establecimientos...")
        cursor_old.execute(SELECT_INGRESOS_ESTABLECIMIENTOS)
        ingresos = cursor_old.fetchall()
        
        if not ingresos:
            logging.warning("No se encontraron registros en ingresos_establecimientos")
            return nominas_mapping
        
        logging.info(f"Procesando {len(ingresos)} registros de ingresos...")
        
        migrados = 0
        ya_existentes = 0
        errores = 0
        
        for ingreso in ingresos:
            ingreso_id = ingreso['id']
            documento = ingreso['documento']
            tipo_documento = ingreso['tipo_documento']
            
            logging.info(f"Procesando ingreso ID {ingreso_id} - Documento: {documento}")
            
            # Obtener ID del operario
            operario_id = get_operario_id(cursor_new, documento, tipo_documento)
            
            if not operario_id:
                logging.error(f"No se encontró operario para documento {documento}. Saltando ingreso {ingreso_id}")
                errores += 1
                continue
            
            # Verificar si la nómina ya existe
            if nomina_exists(cursor_new, operario_id, ingreso['id_establecimiento'], ingreso['id_usuario']):
                ya_existentes += 1
                logging.info(f"Nómina ya existe para operario {operario_id}. Saltando.")
                continue
            
            # Mapear tipo de ingreso
            income_type = map_income_type(ingreso['tipo_ingreso'], ingreso.get('poliza_particular'))
            
            # Determinar status
            status = get_status_from_consumido(ingreso.get('consumido', 0))
            
            # Obtener ID de actividad
            activity_id = get_activity_id(
                cursor_new, 
                activities_map, 
                ingreso.get('actividad'),
                ingreso.get('producto_id')
            )
            
            if not activity_id:
                logging.error(f"No se pudo determinar activity_id para ingreso {ingreso_id}")
                errores += 1
                continue
            
            # Preparar datos de la nómina
            nomina_data = (
                ingreso['fecha_compra'],        # created_at
                ingreso['id_establecimiento'],  # district_id
                income_type,                    # income_type
                status,                         # status
                ingreso['id_usuario'],          # user_id
                activity_id,                    # activity_id
                operario_id                     # operario_id
            )
            
            try:
                # Insertar nómina
                new_nomina_id = insert_nomina(cursor_new, nomina_data)
                nominas_mapping[ingreso_id] = new_nomina_id
                migrados += 1
                
                logging.info(f"Nómina migrada: {ingreso_id} -> {new_nomina_id}")
                
            except Error as e:
                logging.error(f"Error migrando nómina para ingreso {ingreso_id}: {e}")
                errores += 1
                continue
        
        logging.info(f"=== MIGRACIÓN DE NÓMINAS COMPLETADA ===")
        logging.info(f"Total procesados: {len(ingresos)}")
        logging.info(f"Migrados nuevos: {migrados}")
        logging.info(f"Ya existentes: {ya_existentes}")
        logging.info(f"Errores: {errores}")
        
        return nominas_mapping
        
    except Error as e:
        logging.error(f"Error general en migración de nóminas: {e}")
        raise

def validate_migration(cursor_new):
    """
    Valida que la migración de nóminas se haya completado correctamente
    """
    logging.info("Validando migración de nóminas...")
    
    try:
        cursor_new.execute("SELECT COUNT(*) as total FROM nominas")
        result = cursor_new.fetchone()
        actual_count = result['total']
        
        logging.info(f"Nóminas en base de datos: {actual_count}")
        
        # Verificar distribución por income_type
        cursor_new.execute("""
            SELECT income_type, COUNT(*) as cantidad 
            FROM nominas 
            GROUP BY income_type
        """)
        
        income_types = cursor_new.fetchall()
        for income_type in income_types:
            logging.info(f"Income type '{income_type['income_type']}': {income_type['cantidad']}")
        
        # Verificar distribución por status
        cursor_new.execute("""
            SELECT status, COUNT(*) as cantidad 
            FROM nominas 
            GROUP BY status
        """)
        
        statuses = cursor_new.fetchall()
        for status in statuses:
            logging.info(f"Status '{status['status']}': {status['cantidad']}")
            
    except Error as e:
        logging.error(f"Error validando migración: {e}")
