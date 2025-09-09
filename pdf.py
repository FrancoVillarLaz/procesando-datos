from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from io import BytesIO
import os
from datetime import datetime
import locale
from typing import Dict, Any, List

def generar_pdf(persona: Dict[str, Any]) -> Dict[str, bytes]:
    """
    Genera PDFs según el tipo de producto
    
    Args:
        persona: Diccionario con los datos de la persona
        
    Returns:
        Dict con nombre del archivo como key y contenido PDF como bytes
    """
    pdfs = {}
    producto = persona['producto_nombre']
    
    # Configurar zona horaria y locale (equivalente a PHP)
    try:
        locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')
    except locale.Error:
        try:
            locale.setlocale(locale.LC_TIME, 'Spanish_Spain')
        except locale.Error:
            pass  # Usar locale por defecto si no se puede configurar
    
    # Procesar fechas
    fecha_inicial = ""
    fecha_final = ""
    
    if persona.get('fecha_inicial') and persona.get('fecha_final'):
        fecha_inicial = datetime.strptime(persona['fecha_inicial'], '%Y-%m-%d').strftime('%d/%m/%Y')
        fecha_final = datetime.strptime(persona['fecha_final'], '%Y-%m-%d').strftime('%d/%m/%Y')
    else:
        fecha_inicial = None
        fecha_final = None
    
    # Procesar fecha de emisión
    if persona.get('ingreso'):
        fecha_ingreso = datetime.strptime(persona['ingreso'], '%Y-%m-%d %H:%M:%S')
        fecha_actual = fecha_ingreso.strftime('%d de %B de %Y')
        fecha_emision = fecha_ingreso.strftime('%d/%m/%Y')
    else:
        fecha_emision = datetime.now().strftime('%d/%m/%Y')
    
    if producto == 'ESPECTADOR':
        pdf_content = _generar_pdf_espectador(persona, fecha_emision)
        pdfs[f"certificado_{producto}.pdf"] = pdf_content
        
    elif producto == 'BALNEARIO':
        pdf_content = _generar_pdf_balneario(persona, fecha_emision)
        pdfs[f"certificado_{producto}.pdf"] = pdf_content
        
    elif producto == 'TRABAJADOR':
        pdf_content = _generar_pdf_trabajador(persona, fecha_emision)
        pdfs[f"certificado_{producto}.pdf"] = pdf_content
        
    elif producto == 'ESSENCIAL':
        pdf_content = _generar_pdf_essencial(persona, fecha_emision)
        pdfs[f"certificado_{producto}.pdf"] = pdf_content
        
    elif producto == 'OPTIMO':
        pdf_content = _generar_pdf_optimo(persona, fecha_emision)
        pdfs[f"certificado_{producto}.pdf"] = pdf_content
        
    elif producto == 'ELITE':
        pdf_content = _generar_pdf_elite(persona, fecha_emision)
        pdfs[f"certificado_{producto}.pdf"] = pdf_content
        
    elif producto == 'FERIANTES':
        pdf_content = _generar_pdf_feriantes(persona, fecha_emision)
        pdfs[f"certificado_{producto}.pdf"] = pdf_content
        
    elif producto == 'BASIC':
        pdf_content = _generar_pdf_basic(persona, fecha_emision)
        pdfs[f"certificado_{producto}.pdf"] = pdf_content
        
    else:
        raise Exception(f"Producto no reconocido: {producto}")
    
    return pdfs

def _escribir_texto_en_pdf(packet: BytesIO, x: float, y: float, texto: str, font_size: int = 11, font_name: str = "Helvetica"):
    """Función auxiliar para escribir texto en un PDF"""
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont(font_name, font_size)
    can.drawString(x, y, texto)
    can.save()

def _generar_pdf_espectador(persona: Dict[str, Any], fecha_emision: str) -> bytes:
    """Genera PDF para producto ESPECTADOR"""
    plantilla_path = f"archivos/certificado_ESPECTADOR.pdf"
    
    if not os.path.exists(plantilla_path):
        raise FileNotFoundError(f"No se encuentra la plantilla: {plantilla_path}")
    
    # Leer PDF plantilla
    reader = PdfReader(plantilla_path)
    writer = PdfWriter()
    
    # Procesar primera página
    page1 = reader.pages[0]
    
    # Crear overlay con el texto
    packet = BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("Helvetica", 11)
    
    # Coordenadas convertidas de mm a puntos (1mm ≈ 2.83 puntos)
    # Fecha de emisión
    can.drawString(87 * 2.83, (297 - 116) * 2.83, fecha_emision)
    can.drawString(170 * 2.83, (297 - 116) * 2.83, fecha_emision)
    
    # Número de póliza
    can.setFont("Helvetica-Bold", 14)
    can.drawString(120 * 2.83, (297 - 55) * 2.83, '738311')
    can.setFont("Helvetica", 11)
    can.drawString(105 * 2.83, (297 - 98) * 2.83, '738311')
    
    can.save()
    
    # Combinar overlay con página original
    packet.seek(0)
    overlay = PdfReader(packet)
    page1.merge_page(overlay.pages[0])
    writer.add_page(page1)
    
    # Procesar segunda página si existe
    if len(reader.pages) > 1:
        page2 = reader.pages[1]
        
        # Crear overlay para página 2
        packet2 = BytesIO()
        can2 = canvas.Canvas(packet2, pagesize=A4)
        can2.setFont("Helvetica", 11)
        
        # Información de la persona
        texto_persona = f"Nombre: {persona['nombre']} Producto: {persona['producto_nombre']} Documento: {persona['documento']}"
        can2.drawString(20 * 2.83, (297 - 30) * 2.83, texto_persona)
        
        # Fecha en posición específica
        can2.drawString(80 * 2.83, (297 - 215) * 2.83, fecha_emision)
        
        can2.save()
        
        packet2.seek(0)
        overlay2 = PdfReader(packet2)
        page2.merge_page(overlay2.pages[0])
        writer.add_page(page2)
    
    # Generar PDF final
    output_stream = BytesIO()
    writer.write(output_stream)
    return output_stream.getvalue()

def _generar_pdf_balneario(persona: Dict[str, Any], fecha_emision: str) -> bytes:
    """Genera PDF para producto BALNEARIO"""
    plantilla_path = f"archivos/certificado_BALNEARIO.pdf"
    
    if not os.path.exists(plantilla_path):
        raise FileNotFoundError(f"No se encuentra la plantilla: {plantilla_path}")
    
    reader = PdfReader(plantilla_path)
    writer = PdfWriter()
    
    # Primera página
    page1 = reader.pages[0]
    packet = BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("Helvetica", 11)
    
    # Fechas
    can.drawString(87 * 2.83, (297 - 116) * 2.83, fecha_emision)
    can.drawString(170 * 2.83, (297 - 116) * 2.83, fecha_emision)
    
    # Póliza
    can.setFont("Helvetica-Bold", 14)
    can.drawString(120 * 2.83, (297 - 55) * 2.83, '738312')
    can.setFont("Helvetica", 11)
    can.drawString(105 * 2.83, (297 - 98) * 2.83, '738312')
    
    can.save()
    
    packet.seek(0)
    overlay = PdfReader(packet)
    page1.merge_page(overlay.pages[0])
    writer.add_page(page1)
    
    # Segunda página
    if len(reader.pages) > 1:
        page2 = reader.pages[1]
        packet2 = BytesIO()
        can2 = canvas.Canvas(packet2, pagesize=A4)
        can2.setFont("Helvetica", 11)
        
        texto_persona = f"Nombre: {persona['nombre']} Producto: {persona['producto_nombre']} Documento: {persona['documento']}"
        can2.drawString(20 * 2.83, (297 - 30) * 2.83, texto_persona)
        can2.drawString(80 * 2.83, (297 - 215) * 2.83, fecha_emision)
        
        can2.save()
        packet2.seek(0)
        overlay2 = PdfReader(packet2)
        page2.merge_page(overlay2.pages[0])
        writer.add_page(page2)
    
    output_stream = BytesIO()
    writer.write(output_stream)
    return output_stream.getvalue()

def _generar_pdf_trabajador(persona: Dict[str, Any], fecha_emision: str) -> bytes:
    """Genera PDF para producto TRABAJADOR"""
    plantilla_path = f"archivos/certificado_TRABAJADOR.pdf"
    
    if not os.path.exists(plantilla_path):
        raise FileNotFoundError(f"No se encuentra la plantilla: {plantilla_path}")
    
    reader = PdfReader(plantilla_path)
    writer = PdfWriter()
    
    # Primera página
    page1 = reader.pages[0]
    packet = BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("Helvetica", 11)
    
    # Montos
    can.drawString(145 * 2.83, (297 - 90) * 2.83, "$ 15.000.000")
    can.drawString(145 * 2.83, (297 - 94) * 2.83, "$ 15.000.000")
    can.drawString(145 * 2.83, (297 - 98) * 2.83, "$ 15.000.000")
    can.drawString(145 * 2.83, (297 - 102) * 2.83, "$ 3.000.000")
    
    # Fechas
    can.drawString(60 * 2.83, (297 - 111) * 2.83, fecha_emision)
    can.drawString(60 * 2.83, (297 - 115) * 2.83, fecha_emision)
    
    can.save()
    packet.seek(0)
    overlay = PdfReader(packet)
    page1.merge_page(overlay.pages[0])
    writer.add_page(page1)
    
    # Segunda página
    if len(reader.pages) > 1:
        page2 = reader.pages[1]
        packet2 = BytesIO()
        can2 = canvas.Canvas(packet2, pagesize=A4)
        can2.setFont("Helvetica", 11)
        
        texto_persona = f"Nombre: {persona['nombre']} Producto: {persona['producto_nombre']} Documento: {persona['documento']}"
        can2.drawString(20 * 2.83, (297 - 30) * 2.83, texto_persona)
        can2.drawString(140 * 2.83, (297 - 246) * 2.83, fecha_emision)
        
        can2.save()
        packet2.seek(0)
        overlay2 = PdfReader(packet2)
        page2.merge_page(overlay2.pages[0])
        writer.add_page(page2)
    
    output_stream = BytesIO()
    writer.write(output_stream)
    return output_stream.getvalue()

def _generar_pdf_essencial(persona: Dict[str, Any], fecha_emision: str) -> bytes:
    """Genera PDF para producto ESSENCIAL"""
    # Similar a TRABAJADOR con mismo contenido
    return _generar_pdf_trabajador(persona, fecha_emision)

def _generar_pdf_elite(persona: Dict[str, Any], fecha_emision: str) -> bytes:
    """Genera PDF para producto ELITE"""
    plantilla_path = f"archivos/certificado_ELITE.pdf"
    
    if not os.path.exists(plantilla_path):
        raise FileNotFoundError(f"No se encuentra la plantilla: {plantilla_path}")
    
    reader = PdfReader(plantilla_path)
    writer = PdfWriter()
    
    # Primera página
    page1 = reader.pages[0]
    packet = BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("Helvetica", 11)
    
    # Montos más altos para ELITE
    can.drawString(145 * 2.83, (297 - 90) * 2.83, "$ 25.000.000")
    can.drawString(145 * 2.83, (297 - 94) * 2.83, "$ 25.000.000")
    can.drawString(145 * 2.83, (297 - 98) * 2.83, "$ 25.000.000")
    can.drawString(145 * 2.83, (297 - 102) * 2.83, "$ 5.000.000")
    
    # Fechas
    can.drawString(60 * 2.83, (297 - 111) * 2.83, fecha_emision)
    can.drawString(60 * 2.83, (297 - 115) * 2.83, fecha_emision)
    
    can.save()
    packet.seek(0)
    overlay = PdfReader(packet)
    page1.merge_page(overlay.pages[0])
    writer.add_page(page1)
    
    # Segunda página
    if len(reader.pages) > 1:
        page2 = reader.pages[1]
        packet2 = BytesIO()
        can2 = canvas.Canvas(packet2, pagesize=A4)
        can2.setFont("Helvetica", 11)
        
        texto_persona = f"Nombre: {persona['nombre']} Producto: {persona['producto_nombre']} Documento: {persona['documento']}"
        can2.drawString(20 * 2.83, (297 - 30) * 2.83, texto_persona)
        can2.drawString(140 * 2.83, (297 - 246) * 2.83, fecha_emision)
        
        can2.save()
        packet2.seek(0)
        overlay2 = PdfReader(packet2)
        page2.merge_page(overlay2.pages[0])
        writer.add_page(page2)
    
    output_stream = BytesIO()
    writer.write(output_stream)
    return output_stream.getvalue()

def _generar_pdf_feriantes(persona: Dict[str, Any], fecha_emision: str) -> bytes:
    """Genera PDF para producto FERIANTES"""
    # Similar a BALNEARIO
    return _generar_pdf_balneario(persona, fecha_emision)

def _generar_pdf_optimo(persona: Dict[str, Any], fecha_emision: str) -> bytes:
    """Genera PDF para producto OPTIMO"""
    try:
        plantilla_path = f"archivos/certificado_OPTIMO.pdf"
        
        if not os.path.exists(plantilla_path):
            raise FileNotFoundError(f"El archivo de plantilla no existe: {plantilla_path}")
        
        reader = PdfReader(plantilla_path)
        writer = PdfWriter()
        
        # Primera página
        page1 = reader.pages[0]
        packet = BytesIO()
        can = canvas.Canvas(packet, pagesize=A4)
        can.setFont("Helvetica", 11)
        
        # Nombre (propietario o persona)
        nombre_mostrar = persona.get('nombre_prop', persona['nombre'])
        can.drawString(22 * 2.83, (297 - 95) * 2.83, nombre_mostrar)
        
        # Fechas
        can.drawString(150 * 2.83, (297 - 95) * 2.83, fecha_emision)
        can.drawString(178 * 2.83, (297 - 95) * 2.83, fecha_emision)
        
        # Números de póliza y endoso
        can.drawString(105 * 2.83, (297 - 88) * 2.83, '82336')
        can.drawString(129 * 2.83, (297 - 88) * 2.83, '')
        
        # Montos
        can.drawString(105 * 2.83, (297 - 122) * 2.83, '10.000.000')
        can.drawString(105 * 2.83, (297 - 128) * 2.83, '10.000.000')
        can.drawString(105 * 2.83, (297 - 133) * 2.83, '3.000.000')
        can.drawString(105 * 2.83, (297 - 138) * 2.83, '858.000')
        
        # Información de la persona
        can.setFont("Helvetica", 9)
        fecha_nac_texto = persona.get('fecha_nacimiento', 'No disponible') or 'No disponible'
        texto_completo = f"Nombre: {persona['nombre']} Producto: {persona['producto_nombre']} Documento: {persona['documento']} Fecha de Nacimiento: {fecha_nac_texto}"
        can.drawString(20 * 2.83, (297 - 165) * 2.83, texto_completo)
        
        can.save()
        packet.seek(0)
        overlay = PdfReader(packet)
        page1.merge_page(overlay.pages[0])
        writer.add_page(page1)
        
        # Segunda página si existe
        if len(reader.pages) > 1:
            page2 = reader.pages[1]
            writer.add_page(page2)
        
        # Procesar fragmento adicional si existe razón social
        if (persona.get('razon_social_no_repeticion') and 
            persona['razon_social_no_repeticion'] not in [None, ""]):
            
            archivo_fragmento = 'pdf/expertaNoRepe_cropped.pdf'
            if os.path.exists(archivo_fragmento):
                try:
                    fragmento_reader = PdfReader(archivo_fragmento)
                    if len(fragmento_reader.pages) > 0:
                        # Añadir página con fragmento
                        fragmento_page = fragmento_reader.pages[0]
                        
                        # Crear overlay para el fragmento con datos adicionales
                        packet_fragmento = BytesIO()
                        can_fragmento = canvas.Canvas(packet_fragmento, pagesize=A4)
                        can_fragmento.setFont("Helvetica", 11)
                        
                        # Convertir coordenadas de píxeles a mm
                        x_mm = (110.3 / 595) * 210
                        y_mm = (590 / 842) * 297
                        can_fragmento.drawString(x_mm * 2.83, (297 - y_mm) * 2.83, 
                                               persona['razon_social_no_repeticion'])
                        
                        x_mm2 = (410.3 / 595) * 210
                        cuit_texto = persona.get('cuit_no_repeticion', '')
                        can_fragmento.drawString(x_mm2 * 2.83, (297 - y_mm) * 2.83, cuit_texto)
                        
                        can_fragmento.save()
                        packet_fragmento.seek(0)
                        overlay_fragmento = PdfReader(packet_fragmento)
                        fragmento_page.merge_page(overlay_fragmento.pages[0])
                        
                        writer.add_page(fragmento_page)
                        
                except Exception as e:
                    print(f"Error procesando fragmento: {e}")
        
        output_stream = BytesIO()
        writer.write(output_stream)
        return output_stream.getvalue()
        
    except Exception as e:
        raise Exception(f"Error al generar PDF OPTIMO: {str(e)}")

def _generar_pdf_basic(persona: Dict[str, Any], fecha_emision: str) -> bytes:
    """Genera PDF para producto BASIC - Similar a OPTIMO"""
    try:
        plantilla_path = f"archivos/certificado_BASIC.pdf"
        
        if not os.path.exists(plantilla_path):
            raise FileNotFoundError(f"El archivo de plantilla no existe: {plantilla_path}")
        
        reader = PdfReader(plantilla_path)
        writer = PdfWriter()
        
        # Primera página
        page1 = reader.pages[0]
        packet = BytesIO()
        can = canvas.Canvas(packet, pagesize=A4)
        can.setFont("Helvetica", 11)
        
        # Nombre (propietario o persona)
        nombre_mostrar = persona.get('nombre_prop', persona['nombre'])
        can.drawString(22 * 2.83, (297 - 95) * 2.83, nombre_mostrar)
        
        # Fechas
        can.drawString(150 * 2.83, (297 - 95) * 2.83, fecha_emision)
        can.drawString(178 * 2.83, (297 - 95) * 2.83, fecha_emision)
        
        # Números
        can.drawString(105 * 2.83, (297 - 88) * 2.83, '82336')
        can.drawString(129 * 2.83, (297 - 88) * 2.83, '')
        
        # Montos
        can.drawString(105 * 2.83, (297 - 117) * 2.83, '10.000.000')
        can.drawString(105 * 2.83, (297 - 123) * 2.83, '10.000.000')
        can.drawString(105 * 2.83, (297 - 128) * 2.83, '3.000.000')
        can.drawString(105 * 2.83, (297 - 133) * 2.83, '858.000')
        
        # Información de la persona
        can.setFont("Helvetica", 9)
        fecha_nac_texto = persona.get('fecha_nacimiento', 'No disponible') or 'No disponible'
        texto_completo = f"Nombre: {persona['nombre']} Producto: {persona['producto_nombre']} Documento: {persona['documento']} Fecha de Nacimiento: {fecha_nac_texto}"
        can.drawString(20 * 2.83, (297 - 165) * 2.83, texto_completo)
        
        can.save()
        packet.seek(0)
        overlay = PdfReader(packet)
        page1.merge_page(overlay.pages[0])
        writer.add_page(page1)
        
        # Segunda página si existe
        if len(reader.pages) > 1:
            page2 = reader.pages[1]
            writer.add_page(page2)
        
        # Nota: En el código PHP hay un typo 'razon_socia_no_repeticion' vs 'razon_social_no_repeticion'
        # Asumo que debería ser 'razon_social_no_repeticion'
        if (persona.get('razon_social_no_repeticion') and 
            persona['razon_social_no_repeticion'] not in [None, ""]):
            
            archivo_fragmento = 'pdf/expertaNoRepe_cropped.pdf'
            if os.path.exists(archivo_fragmento):
                try:
                    fragmento_reader = PdfReader(archivo_fragmento)
                    if len(fragmento_reader.pages) > 0:
                        fragmento_page = fragmento_reader.pages[0]
                        
                        packet_fragmento = BytesIO()
                        can_fragmento = canvas.Canvas(packet_fragmento, pagesize=A4)
                        can_fragmento.setFont("Helvetica", 11)
                        
                        x_mm = (110.3 / 595) * 210
                        y_mm = (590 / 842) * 297
                        can_fragmento.drawString(x_mm * 2.83, (297 - y_mm) * 2.83, 
                                               persona['razon_social_no_repeticion'])
                        
                        x_mm2 = (410.3 / 595) * 210
                        cuit_texto = persona.get('cuit_no_repeticion', '')
                        can_fragmento.drawString(x_mm2 * 2.83, (297 - y_mm) * 2.83, cuit_texto)
                        
                        can_fragmento.save()
                        packet_fragmento.seek(0)
                        overlay_fragmento = PdfReader(packet_fragmento)
                        fragmento_page.merge_page(overlay_fragmento.pages[0])
                        
                        writer.add_page(fragmento_page)
                        
                except Exception as e:
                    print(f"Error procesando fragmento: {e}")
        
        output_stream = BytesIO()
        writer.write(output_stream)
        return output_stream.getvalue()
        
    except Exception as e:
        raise Exception(f"Error al generar PDF BASIC: {str(e)}")

# Ejemplo de uso:
if __name__ == "__main__":
    # Datos de ejemplo
    persona_ejemplo = {
        'nombre': 'Juan Pérez',
        'documento': '12345678',
        'producto_nombre': 'BASIC',
        'ingreso': '2023-12-01 10:30:00',
        'salida': None,
        'nombre_prop': 'Juan Pérez',
        'documento_prop': '12345678',
        'fecha_nacimiento': '1980-05-15',
        'razon_social_no_repeticion': 'Empresa Ejemplo SRL',
        'cuit_no_repeticion': '20-12345678-9'
    }
    
    try:
        pdfs_generados = generar_pdf(persona_ejemplo)
        print(f"PDFs generados: {list(pdfs_generados.keys())}")
        
        # Guardar PDF de ejemplo
        for nombre_archivo, contenido_pdf in pdfs_generados.items():
            with open(nombre_archivo, 'wb') as f:
                f.write(contenido_pdf)
            print(f"Guardado: {nombre_archivo}")
            
    except Exception as e:
        print(f"Error: {e}")