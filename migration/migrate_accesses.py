"""
Migración de accesos simplificada:
- Primero determina qué filas migrar (SELECT)
- Luego inserta todo de una vez (executemany)
- Muestra progreso básico
"""

import logging
from typing import Dict, Optional, List, Tuple

def migrate_accesses(cursor_old, cursor_new, dry_run=False):
    logging.info("=== INICIANDO MIGRACION DE ACCESOS SIMPLIFICADA ===")

    # Cargar historial completo
    cursor_old.execute("""
        SELECT id, ingresos_establecimientos_id, fecha_hora_entrada, fecha_hora_salida
        FROM ingresos_establecimientos_historial
        ORDER BY id
    """)
    historial = cursor_old.fetchall()
    total = len(historial)
    logging.info(f"Total registros en historial: {total}")

    # Precargar accesos existentes
    cursor_new.execute("SELECT nomina_id, created_at, access_type FROM accesses")
    existing_accesses = set()
    for r in cursor_new.fetchall():
        nomina_id = r['nomina_id'] if isinstance(r, dict) else r[0]
        created_at = r['created_at'] if isinstance(r, dict) else r[1]
        atype = r['access_type'] if isinstance(r, dict) else r[2]
        existing_accesses.add((int(nomina_id), created_at, atype))

    # Caches
    ingresos_cache: Dict[int, Dict] = {}
    nomina_cache: Dict[str, int] = {}

    inserts: List[Tuple[str, str, int]] = []

    processed = 0
    skipped_no_nomina = 0

    for row in historial:
        processed += 1
        ingresos_id = row['ingresos_establecimientos_id'] if isinstance(row, dict) else row[1]
        if not ingresos_id:
            skipped_no_nomina += 1
            continue
        ingresos_id = int(ingresos_id)

        # Obtener ingreso desde cache o DB
        ingreso = ingresos_cache.get(ingresos_id)
        if not ingreso:
            cursor_old.execute("""
                SELECT documento, tipo_ingreso, id_poliza, id_usuario, id_establecimiento
                FROM ingresos_establecimientos WHERE id=%s
            """, (ingresos_id,))
            r = cursor_old.fetchone()
            if not r:
                skipped_no_nomina += 1
                ingresos_cache[ingresos_id] = None
                continue
            ingreso = r if isinstance(r, dict) else {
                'documento': r[0], 'tipo_ingreso': r[1],
                'id_poliza': r[2], 'id_usuario': r[3], 'id_establecimiento': r[4]
            }
            ingresos_cache[ingresos_id] = ingreso

        # Saltar si no es trabajador
        if ingreso['tipo_ingreso'] != 'Trabajador' or ingreso['id_poliza'] is not None:
            skipped_no_nomina += 1
            continue

        # Buscar nomina_id (cache simple por documento+user+establecimiento)
        key = f"{ingreso['documento']}_{ingreso['id_usuario']}_{ingreso['id_establecimiento']}"
        if key in nomina_cache:
            nomina_id = nomina_cache[key]
        else:
            cursor_new.execute("""
                SELECT n.id FROM nominas n
                JOIN operarios o ON n.operario_id=o.id
                WHERE o.document_number=%s
                  AND n.user_id=%s
                  AND n.district_id=%s
                ORDER BY n.created_at DESC LIMIT 1
            """, (ingreso['documento'], ingreso['id_usuario'], ingreso['id_establecimiento']))
            r = cursor_new.fetchone()
            if not r:
                skipped_no_nomina += 1
                continue
            nomina_id = r['id'] if isinstance(r, dict) else r[0]
            nomina_cache[key] = nomina_id

        # ENTRADA
        fecha_entrada = row['fecha_hora_entrada'] if isinstance(row, dict) else row[2]
        if fecha_entrada and (nomina_id, fecha_entrada, 'ENTRADA') not in existing_accesses:
            inserts.append(('ENTRADA', fecha_entrada, int(nomina_id)))
            existing_accesses.add((nomina_id, fecha_entrada, 'ENTRADA'))

        # SALIDA
        fecha_salida = row['fecha_hora_salida'] if isinstance(row, dict) else row[3]
        if fecha_salida and (nomina_id, fecha_salida, 'SALIDA') not in existing_accesses:
            inserts.append(('SALIDA', fecha_salida, int(nomina_id)))
            existing_accesses.add((nomina_id, fecha_salida, 'SALIDA'))

        # Progreso simple cada 500 filas
        if processed % 500 == 0:
            logging.info(f"Procesados {processed}/{total} registros...")

    logging.info(f"Registros sin nómina: {skipped_no_nomina}")
    logging.info(f"Total inserts a realizar: {len(inserts)}")

    # Ejecutar inserts
    if not dry_run and inserts:
        insert_query = "INSERT INTO accesses (access_type, created_at, nomina_id) VALUES (%s,%s,%s)"
        cursor_new.executemany(insert_query, inserts)

    return {
        'procesados': processed,
        'entradas_migradas': sum(1 for x in inserts if x[0]=='ENTRADA'),
        'salidas_migradas': sum(1 for x in inserts if x[0]=='SALIDA'),
        'saltados_duplicados': 0,
        'nominas_no_encontradas': skipped_no_nomina,
        'errores': 0
    }
