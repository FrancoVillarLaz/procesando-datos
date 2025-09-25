"""
Migración de datos desde ingresos_establecimientos hacia operarios
Siguiendo la lógica del proyecto existente
"""

import logging
from datetime import date
from mysql.connector import Error

# Queries específicas para esta migración
SELECT_UNIQUE_OPERARIOS = """
    SELECT DISTINCT 
        ie.documento,
        ie.tipo_documento,
        ie.nombre,
        MIN(ie.fecha_compra) as primera_fecha
    FROM ingresos_establecimientos ie
    WHERE ie.documento IS NOT NULL 
        AND ie.tipo_documento IS NOT NULL
        AND ie.nombre IS NOT NULL
    GROUP BY ie.documento, ie.tipo_documento
"""

SELECT_OPERARIO_BY_DOCUMENTO = """
    SELECT * FROM operarios WHERE document_number = %s AND document_type = %s
"""

INSERT_OPERARIOS = """
    INSERT INTO operarios (
        created_at, date_of_birth, document_number, document_type,
        email, first_name, last_name, phone
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

def map_document_type(tipo_documento):
    """
    Mapea el tipo de documento al enum de la tabla destino
    """
    mapping = {
        'DNI': 'DNI',
        'CUIL': 'CUIL', 
        'CUIT': 'CUIT',
        'CEDULA': 'CEDULA',
        'PASAPORTE': 'PASAPORTE'
    }
    return mapping.get(tipo_documento, 'DNI')

def split_name(full_name):
    """
    Separa el nombre completo en nombre y apellido
    Maneja casos especiales comunes
    """
    if not full_name or not full_name.strip():
        return '', ''
    
    # Limpiar el nombre
    name_clean = full_name.strip()
    
    # Si contiene comas, asumir formato "Apellido, Nombre"
    if ',' in name_clean:
        parts = name_clean.split(',', 1)
        last_name = parts[0].strip()
        first_name = parts[1].strip() if len(parts) > 1 else ''
        return first_name, last_name
    
    # Separar por espacios
    name_parts = name_clean.split()
    
    if len(name_parts) == 1:
        return name_parts[0], ''
    elif len(name_parts) == 2:
        return name_parts[0], name_parts[1]
    else:
        # Más de 2 partes: primer palabra = nombre, resto = apellido
        first_name = name_parts[0]
        last_name = ' '.join(name_parts[1:])
        return first_name, last_name

def get_unique_operarios(cursor_old):
    """
    Obtiene los operarios únicos de la tabla ingresos_establecimientos
    """
    logging.info("Obteniendo operarios únicos desde ingresos_establecimientos...")
    
    try:
        cursor_old.execute(SELECT_UNIQUE_OPERARIOS)
        operarios = cursor_old.fetchall()
        
        logging.info(f"Se encontraron {len(operarios)} operarios únicos para migrar")
        return operarios
        
    except Error as e:
        logging.error(f"Error al obtener operarios únicos: {e}")
        return []

def operario_exists(cursor_new, documento, tipo_documento):
    """
    Verifica si un operario ya existe en la tabla destino
    """
    document_type_mapped = map_document_type(tipo_documento)
    
    try:
        cursor_new.execute(SELECT_OPERARIO_BY_DOCUMENTO, (documento, document_type_mapped))
        existing_operario = cursor_new.fetchone()
        return existing_operario is not None, existing_operario
        
    except Error as e:
        logging.error(f"Error verificando existencia de operario {documento}: {e}")
        return False, None

def insert_operario(cursor_new, operario_data):
    """
    Inserta un nuevo operario en la tabla destino
    """
    try:
        cursor_new.execute(INSERT_OPERARIOS, operario_data)
        new_id = cursor_new.lastrowid
        logging.info(f"Operario insertado con ID: {new_id}")
        return new_id
        
    except Error as e:
        logging.error(f"Error al insertar operario: {e}")
        raise

def migrate_operarios(cursor_old, cursor_new):
    """
    Función principal para migrar operarios
    Retorna un diccionario con mapeo de documentos a IDs
    """
    logging.info("=== INICIANDO MIGRACIÓN DE OPERARIOS ===")
    
    # Diccionario para mapear documento -> ID del operario
    operarios_mapping = {}
    
    try:
        # Obtener operarios únicos
        operarios_unicos = get_unique_operarios(cursor_old)
        
        if not operarios_unicos:
            logging.warning("No se encontraron operarios únicos para migrar")
            return operarios_mapping
        
        migrados = 0
        ya_existentes = 0
        
        for operario in operarios_unicos:
            documento = operario['documento']
            tipo_documento = operario['tipo_documento']
            nombre = operario['nombre']
            primera_fecha = operario['primera_fecha']
            
            logging.info(f"Procesando operario: {nombre} - Documento: {documento}")
            
            # Verificar si ya existe
            exists, existing_operario = operario_exists(cursor_new, documento, tipo_documento)
            
            if exists:
                operarios_mapping[documento] = existing_operario['id']
                ya_existentes += 1
                logging.info(f"Operario {documento} ya existe con ID: {existing_operario['id']}")
                continue
            
            # Separar nombre y apellido
            first_name, last_name = split_name(nombre)
            
            # Mapear tipo de documento
            document_type = map_document_type(tipo_documento)
            
            # Preparar datos para inserción
            operario_data = (
                primera_fecha,  # created_at
                None,           # date_of_birth
                documento,      # document_number
                document_type,  # document_type
                None,           # email
                first_name,     # first_name
                last_name,      # last_name
                None            # phone
            )
            
            try:
                # Insertar operario
                new_id = insert_operario(cursor_new, operario_data)
                operarios_mapping[documento] = new_id
                migrados += 1
                
                logging.info(f"Operario migrado: {nombre} -> ID: {new_id}")
                
            except Error as e:
                logging.error(f"Error migrando operario {documento}: {e}")
                continue
        
        logging.info(f"=== MIGRACIÓN DE OPERARIOS COMPLETADA ===")
        logging.info(f"Total procesados: {len(operarios_unicos)}")
        logging.info(f"Migrados nuevos: {migrados}")
        logging.info(f"Ya existentes: {ya_existentes}")
        
        return operarios_mapping
        
    except Error as e:
        logging.error(f"Error general en migración de operarios: {e}")
        raise

def validate_migration(cursor_new, expected_count):
    """
    Valida que la migración se haya completado correctamente
    """
    logging.info("Validando migración de operarios...")
    
    try:
        cursor_new.execute("SELECT COUNT(*) as total FROM operarios")
        result = cursor_new.fetchone()
        actual_count = result['total']
        
        logging.info(f"Operarios en base de datos: {actual_count}")
        
        # Verificar algunos operarios random
        cursor_new.execute("SELECT * FROM operarios LIMIT 5")
        sample_operarios = cursor_new.fetchall()
        
        for operario in sample_operarios:
            logging.info(f"Operario ejemplo: {operario['first_name']} {operario['last_name']} - {operario['document_number']}")
            
    except Error as e:
        logging.error(f"Error validando migración: {e}")    