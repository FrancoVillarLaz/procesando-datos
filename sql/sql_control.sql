
SELECT ie.*, p.fecha_vencimiento
	FROM ingresos_establecimientos ie
    LEFT JOIN polizas p ON ie.id_poliza = p.id
    WHERE ie.documento = 33149336
    AND ie.id_establecimiento = 15
    AND ie.consumido = 1
	ORDER BY ie.tipo_ingreso ASC, ie.poliza_particular DESC, p.fecha_vencimiento DESC, ie.id DESC;
                   

SELECT id_usuario
	FROM ingresos_establecimientos
	WHERE documento = 34872320 
	AND id_establecimiento = 13 
	AND consumido = 1
	ORDER BY id DESC LIMIT 1
	
	
WITH RankedIngresos AS (
    SELECT
        ie.id_usuario,
        ie.documento,
        ie.poliza_particular, 
        ieh.id AS historial_id,
        ieh.fecha_hora_entrada,
        ieh.fecha_hora_salida ,
        ieh.ingresos_establecimientos_id,
        ROW_NUMBER() OVER(
            PARTITION BY ie.documento, DATE(ieh.fecha_hora_entrada) 
            ORDER BY ieh.fecha_hora_entrada
        ) AS row_num
    FROM
        ingresos_establecimientos ie
    LEFT JOIN
        ingresos_establecimientos_historial ieh ON ie.id = ieh.ingresos_establecimientos_id
    WHERE
        ie.poliza_particular = 0
        AND ieh.fecha_hora_entrada >= '2025-08-26 00:00:00'
),
RankedCredits AS (
    SELECT
        ch.user_id,
        ch.operation_type,
        ch.buy_date,
        ROW_NUMBER() OVER(
            PARTITION BY ch.user_id, DATE(ch.buy_date) 
            ORDER BY ch.buy_date
        ) AS row_num
    FROM
        credits.credits_historial ch
    WHERE
        ch.operation_type = 'consume'
)
SELECT
    ri.id_usuario,
    u.correo,
    ri.documento,
    ri.poliza_particular, 
    ri.historial_id,
    ri.fecha_hora_entrada,
    ri.fecha_hora_salida ,
    ri.ingresos_establecimientos_id,
    rc.operation_type,
    rc.buy_date AS fecha_compra_credito
FROM
    RankedIngresos ri
LEFT JOIN
    usuarios u ON ri.id_usuario = u.id
LEFT JOIN
    RankedCredits rc ON ri.id_usuario = rc.user_id
    AND DATE(ri.fecha_hora_entrada) = DATE(rc.buy_date)
    AND rc.row_num = 1
WHERE
    ri.row_num = 1
ORDER BY
    ri.fecha_hora_entrada DESC;


-- ============================
-- MIGRATION buena
-- ============================

