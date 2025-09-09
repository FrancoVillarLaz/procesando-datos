SELECT 
    p.pdf_nomina AS ruta_actual,
    f.nombre_original,
    f.nombre_guardado,
    f.nombre_guardado AS nueva_ruta
FROM 
    inncome.polizas p
JOIN 
    file_paths.archivos f ON REPLACE(p.pdf_nomina, 'polizas/', '') = f.nombre_original;

UPDATE inncome.polizas p
JOIN file_paths.archivos f ON REPLACE(p.pdf_nomina, 'polizas/', '') = f.nombre_original
SET p.pdf_nomina = f.nombre_guardado;
