import logging
from mysql.connector import Error
from datetime import date

SELECT_POLIZAS = """
    SELECT 
        id,
        nro_poliza,
        compania_seguros,
        pdf_poliza,
        pdf_nomina,
        pdf_pago,
        fecha_emision,
        fecha_vencimiento,
        id_usuario
    FROM polizas
    ORDER BY id
"""

INSERT_POLIZA_PARTICULAR = """
INSERT INTO polizas_particulares (
    id, district_id, end_date, insurance_company,
    insured_payroll_pdf_url, payment_receipt_pdf_url,
    policy_number, policy_pdf_url,
    policy_state, policy_process_status,
    start_date, user_id
) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
ON DUPLICATE KEY UPDATE
    district_id = VALUES(district_id),
    end_date = VALUES(end_date),
    insurance_company = VALUES(insurance_company),
    insured_payroll_pdf_url = VALUES(insured_payroll_pdf_url),
    payment_receipt_pdf_url = VALUES(payment_receipt_pdf_url),
    policy_pdf_url = VALUES(policy_pdf_url),
    policy_state = VALUES(policy_state),
    policy_process_status = VALUES(policy_process_status),
    start_date = VALUES(start_date),
    user_id = VALUES(user_id)
"""

INSERT_NOMINA_POLIZA = """
    INSERT IGNORE INTO nomina_poliza (fecha_vencimiento, nomina_id, poliza_id)
    VALUES (%s,%s,%s)
"""

SELECT_NOMINA_FOR_USER = """
    SELECT id FROM nominas
    WHERE user_id = %s
    ORDER BY id DESC LIMIT 1
"""

SELECT_POLIZA_PARTICULAR_BY_NUMBER = """
    SELECT id FROM polizas_particulares WHERE policy_number = %s
"""

def migrate_polizas(cursor_old, cursor_new):
    logging.info("=== INICIANDO MIGRACIÓN DE PÓLIZAS ===")
    
    try:
        cursor_new.execute("SET FOREIGN_KEY_CHECKS=0")  # desactivar FK

        cursor_old.execute(SELECT_POLIZAS)
        polizas = cursor_old.fetchall()
        if not polizas:
            logging.warning("No se encontraron pólizas para migrar.")
            return
        
        migradas = 0
        for poliza in polizas:
            poliza_id = poliza['id']  # mantenemos el ID original
            district_id = None
            end_date = poliza['fecha_vencimiento'] or poliza['fecha_emision'] or date.today()
            start_date = poliza['fecha_emision'] or poliza['fecha_vencimiento'] or date.today() 
            poliza_data = (
                poliza_id,
                district_id,
                end_date,
                poliza['compania_seguros'],
                poliza.get('pdf_nomina'),
                poliza.get('pdf_pago'),
                poliza['nro_poliza'],
                poliza.get('pdf_poliza'),
                'ACTIVO',
                'ACEPTADO',
                start_date,
                poliza['id_usuario']
            )

            cursor_new.execute(INSERT_POLIZA_PARTICULAR, poliza_data)

            cursor_new.execute(SELECT_POLIZA_PARTICULAR_BY_NUMBER, (poliza['nro_poliza'],))
            poliza_particular = cursor_new.fetchone()
            if not poliza_particular:
                logging.error(f"No se pudo recuperar la póliza {poliza['nro_poliza']} luego del insert.")
                continue

            poliza_id_final = poliza_particular['id']

            cursor_new.execute(SELECT_NOMINA_FOR_USER, (poliza['id_usuario'],))
            nomina = cursor_new.fetchone()
            if nomina:
                cursor_new.execute(
                    INSERT_NOMINA_POLIZA,
                    (end_date, nomina['id'], poliza_id_final)
                )
            
            migradas += 1
        
        cursor_new.execute("SET FOREIGN_KEY_CHECKS=1")  # reactivar FK
        logging.info(f"=== MIGRACIÓN DE PÓLIZAS COMPLETADA: {migradas} migradas ===")
    
    except Error as e:
        cursor_new.execute("SET FOREIGN_KEY_CHECKS=1")  # asegurarse de reactivar FK incluso en error
        logging.error(f"Error general migración pólizas: {e}")
        raise
