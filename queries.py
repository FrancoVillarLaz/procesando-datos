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
## Yo sé que deberia ordenarlo, pero es para practicar la busqueda de nvim obviamente :p
