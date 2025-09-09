import logging
import conexion
import queries
from mysql.connector import Error



def get_roles(cursor):
    
    """Obtiene los roles desde la tabla 'roles'."""
    
    logging.info("Cargando roles desde la tabla 'roles'...")
    cursor.execute("SELECT id, name FROM roles")
    roles = {row['name']: row['id'] for row in cursor.fetchall()}
    logging.info(f"Roles encontrados: {roles}")
    return roles

def get_old_users(cursor):
    """Obtiene todos los usuarios de la tabla 'usuarios'."""
    logging.info("Cargando usuarios desde la tabla 'usuarios'...")
    cursor.execute(queries.SELECT_ALL_OLD_USUARIOS)
    usuarios = cursor.fetchall()
    if not usuarios:
        logging.warning("No se encontraron usuarios para migrar. Finalizando.")
    return usuarios

def migrate_user(cursor_old, cursor_new, usuario, roles):
    """Migra un usuario individual y le asigna su rol."""
    try:
        # Verificar si el usuario ya existe en la base de datos nueva
        cursor_new.execute("SELECT id FROM users WHERE email = %s", (usuario.get('correo'),))
        if cursor_new.fetchone():
            logging.info(f"Usuario {usuario.get('correo')} ya existe. Saltando la migración.")
            return

        # Preparar datos del usuario
        user_data = (
            usuario.get('nombre'),
            usuario.get('apellido'),
            usuario.get('correo'),
            usuario.get('clave'),
            usuario.get('documento'),
            usuario.get('id_establecimiento'),
            usuario.get('lote'),
            usuario.get('manzana'),
            usuario.get('correo'),
            usuario.get('activo'), 
            1, 1, 1,
            'No especificado'
        )

        cursor_new.execute(queries.INSERT_USER, user_data)
        new_user_id = cursor_new.lastrowid

        # Asignar rol al usuario
        role_mapping = {
            0: "ADMIN", 1: "ESTABLECIMIENTO", 2: "GUARDIA",
            3: "PROPIETARIO", 4: "NO PROPIETARIO", 5: "FIZCA", 6: "EMPRESA"
        }
        original_role = usuario.get('tipo_usuario')
        role_name = role_mapping.get(original_role)
        role_id = roles.get(role_name)

        if role_id:
            cursor_new.execute(queries.INSERT_ROLE, (new_user_id, role_id))
            logging.info(f"Usuario {usuario.get('correo')} migrado con ID {new_user_id} y rol {role_name}.")
        else:
            logging.warning(f"Rol '{role_name}' no encontrado para el usuario '{usuario.get('correo')}'.")

    except Error as e:
        logging.error(f"Error al migrar usuario {usuario.get('correo')}: {e}")