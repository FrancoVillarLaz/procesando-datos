# Consultas SQL para la migración
INSERT_ROLE = "INSERT INTO user_roles (user_id, role_id) VALUES (%s, %s)"

INSERT_USER = """
INSERT INTO users (
    nombre, apellido, email, password, documento, establecimiento_id,
    lote, manzana, username, enabled, account_non_expired,
    account_non_locked, credentials_non_expired, genero
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

SELECT_ESTABLECIMIENTOS_OLD = "SELECT * FROM establecimientos_old WHERE id = %s"

SELECT_ESTABLECIMIENTO = "SELECT * FROM establecimientos WHERE cuit = %s"
INSERT_ESTABLECIMIENTOS = """
INSERT INTO establecimientos (
    cuit, domicilio, email, fecha_creacion, localidad, pais, provincia, razon_social, telefono
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

SELECT_ALL_OLD_USUARIOS = "SELECT * FROM usuarios"

SELECT_ALL_OLD_TRABAJADORES = "SELECT * FROM ingresos_establecimientos"

SELECT_TRABAJADOR_BY_DOCUMENTO = "SELECT * FROM operarios WHERE document_number = %s"

SELECT_ALL_ACTIVITIES = "SELECT * FROM activities" 

SELECT_ACTIVITY_BY_NAME = "SELECT * FROM activities WHERE name = %s"

INSERT_OPERARIOS = """INSERT INTO operarios (
created_at, date_of_birth, document_number, document_type,email, first_name, last_name, phone ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""
INSERT_NOMINA = """INSERT INTO nominas 
(created_at, district_id,income_type,status,user_id,activity_id,operario_id) 
VALUES (%s, %s, %s, %s, %s, %s, %s)"""
""

SELECT_ALL_OLD_INGRESOS = """
SELECT id, establecimiento_id, fecha_ingreso, usuario_id, tipo_acceso
FROM ingresos_establecimientos_historial
"""

INSERT_ACCESS = """
INSERT INTO accesses (establecimiento_id, fecha_ingreso, usuario_id, tipo_acceso)
VALUES (%s, %s, %s, %s)
"""

SELECT_NOMINA_EXISTENTE = """
SELECT * FROM nominas
WHERE user_id = %s AND operario_id = %s
"""

INSERT_ACCESS = """
INSERT INTO accesses (access_type, created_at, pdf_name, nomina_id)
VALUES (%s, %s, %s, %s)
"""
SELECT_HISTORIAL_INGRESOS = """
    SELECT 
        ieh.id,
        ieh.ingresos_establecimientos_id,
        ieh.fecha_hora_entrada,
        ieh.fecha_hora_salida,
        ie.documento,
        ie.tipo_documento,
        ie.id_establecimiento,
        ie.id_usuario
    FROM ingresos_establecimientos_historial ieh
    INNER JOIN ingresos_establecimientos ie ON ieh.ingresos_establecimientos_id = ie.id
    WHERE ieh.fecha_hora_entrada IS NOT NULL OR ieh.fecha_hora_salida IS NOT NULL
    ORDER BY ieh.id
"""

SELECT_NOMINA_BY_CRITERIA = """
    SELECT n.id 
    FROM nominas n
    INNER JOIN operarios o ON n.operario_id = o.id
    WHERE o.document_number = %s 
        AND o.document_type = %s
        AND n.district_id = %s 
        AND n.user_id = %s
    LIMIT 1
"""

INSERT_ACCESS = """
    INSERT INTO accesses (access_type, created_at, pdf_name, nomina_id)
    VALUES (%s, %s, %s, %s)
"""

INSERT_ACCESS_EXISTS = """|
 "SELECT 1 FROM accesses WHERE nomina_id=%s AND created_at=%s AND access_type=%s LIMIT |1"
"""
# Consultas para migración de accesos
SELECT_HISTORIAL_INGRESOS = """
    SELECT 
        h.*,
        ie.documento,
        ie.tipo_documento,
        ie.id_establecimiento,
        ie.id_usuario
    FROM ingresos_establecimientos_historial h
    LEFT JOIN ingresos_establecimientos ie ON h.ingresos_establecimientos_id = ie.id
    ORDER BY h.id
"""

SELECT_ACCESS_EXISTS = """
    SELECT 1 
    FROM accesses 
    WHERE nomina_id = %s 
      AND created_at = %s 
      AND access_type = %s 
    LIMIT 1
"""

INSERT_ACCESS = """
    INSERT INTO accesses (access_type, created_at, pdf_name, nomina_id) 
    VALUES (%s, %s, %s, %s)
"""

SELECT_NOMINA_BY_CRITERIA = """
    SELECT n.id
    FROM nominas n
    LEFT JOIN operarios o ON n.operario_id = o.id
    WHERE o.document_number = %s 
      AND o.document_type = %s
      AND n.establishment_old_id = %s 
      AND n.user_old_id = %s
    LIMIT 1
"""

# Consultas para validación
SELECT_TOTAL_ACCESSES = """
    SELECT COUNT(*) as total FROM accesses
"""

SELECT_ACCESSES_BY_TYPE = """
    SELECT access_type, COUNT(*) as cantidad 
    FROM accesses 
    GROUP BY access_type
"""

SELECT_NOMINAS_WITH_ACCESSES = """
    SELECT COUNT(DISTINCT nomina_id) as nominas_relacionadas 
    FROM accesses
"""

SELECT_ACCESSES_WITHOUT_NOMINA = """
    SELECT COUNT(*) as sin_nomina 
    FROM accesses 
    WHERE nomina_id IS NULL
"""

SELECT_ACCESSES_WITHOUT_DATE = """
    SELECT COUNT(*) as fechas_invalidas 
    FROM accesses 
    WHERE created_at IS NULL
"""

SELECT_ACCESS_EXAMPLES = """
    SELECT a.access_type, a.created_at, n.id as nomina_id 
    FROM accesses a 
    INNER JOIN nominas n ON a.nomina_id = n.id 
    ORDER BY a.created_at DESC 
    LIMIT 5
"""

SELECT_TEMPORAL_DISTRIBUTION = """
    SELECT 
        DATE(created_at) as fecha,
        COUNT(*) as cantidad
    FROM accesses 
    GROUP BY DATE(created_at) 
    ORDER BY fecha DESC 
    LIMIT 10
"""

# Consultas para estadísticas
SELECT_ORIGINAL_STATS = """
    SELECT 
        COUNT(*) as total_historial, 
        COUNT(fecha_hora_entrada) as total_entradas, 
        COUNT(fecha_hora_salida) as total_salidas 
    FROM ingresos_establecimientos_historial
"""

SELECT_MIGRATED_STATS = """
    SELECT 
        COUNT(*) as total_accesos, 
        SUM(CASE WHEN access_type = 'ENTRADA' THEN 1 ELSE 0 END) as entradas_migradas, 
        SUM(CASE WHEN access_type = 'SALIDA' THEN 1 ELSE 0 END) as salidas_migradas 
    FROM accesses
"""

# Consultas auxiliares para búsqueda de nóminas
SELECT_OPERARIO_BY_DOCUMENT = """
    SELECT id 
    FROM operarios 
    WHERE document_number = %s AND document_type = %s 
    LIMIT 1
"""

SELECT_NOMINA_BY_OPERARIO = """
    SELECT id 
    FROM nominas 
    WHERE operario_id = %s AND establishment_old_id = %s 
    LIMIT 1
"""

SELECT_NOMINA_BY_USER_ESTABLISHMENT = """
    SELECT id 
    FROM nominas 
    WHERE user_old_id = %s AND establishment_old_id = %s 
    ORDER BY created_at DESC 
    LIMIT 1
"""

SELECT_NOMINA_BY_DOCUMENT_FALLBACK = """
    SELECT n.id 
    FROM nominas n
    LEFT JOIN operarios o ON n.operario_id = o.id
    WHERE o.document_number = %s AND o.document_type = %s
    ORDER BY n.created_at DESC
    LIMIT 1
"""
