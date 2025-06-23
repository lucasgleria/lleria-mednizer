import os
import re
from datetime import datetime
from pathlib import Path
from src.config.constants import MEDICINE_KEYWORDS, MEDIDA_KEYWORDS
from src.config.settings import OCR

# Constante local baseada nas configurações
OCR_CONFIDENCE_THRESHOLD = OCR.get("confidence_threshold_value", 0.7)

def extract_medicine_name(text):
    """Extrai o nome do medicamento do texto usando a lista de palavras-chave."""
    text = text.lower()
    for keyword in MEDICINE_KEYWORDS:
        if keyword.lower() in text:
            return keyword
    return None

def extract_quantity_and_measure(text):
    """Extrai quantidade e unidade de medida do texto."""
    # Padrão para encontrar números seguidos de unidades de medida
    pattern = r'(\d+(?:[.,]\d+)?)\s*(' + '|'.join(MEDIDA_KEYWORDS) + ')'
    match = re.search(pattern, text.lower())
    
    if match:
        quantidade = float(match.group(1).replace(',', '.'))
        medida = match.group(2)
        return quantidade, medida
    return None, None

def format_date(date_str):
    """Formata a data para o padrão dd/mm/yyyy."""
    try:
        date = datetime.strptime(date_str, "%d/%m/%Y")
        return date.strftime("%d/%m/%Y")
    except ValueError:
        return None

def validate_date(date_str):
    """Valida se a string é uma data válida no formato dd/mm/yyyy."""
    try:
        datetime.strptime(date_str, "%d/%m/%Y")
        return True
    except ValueError:
        return False

def get_file_extension(filepath):
    """Retorna a extensão do arquivo em minúsculas."""
    return os.path.splitext(filepath)[1].lower()

def is_valid_image(filepath):
    """Verifica se o arquivo é uma imagem válida."""
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']
    return get_file_extension(filepath) in valid_extensions

def is_valid_pdf(filepath):
    """Verifica se o arquivo é um PDF válido."""
    return get_file_extension(filepath) == '.pdf'

def create_unique_filename(directory, original_filename):
    """Cria um nome de arquivo único baseado no timestamp."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    extension = os.path.splitext(original_filename)[1]
    return os.path.join(directory, f"{timestamp}{extension}")

def format_serial_data(data):
    """Formata os dados recebidos da porta serial."""
    try:
        # Remove caracteres não desejados
        data = data.strip().decode('utf-8')
        # Divide os dados em linhas
        lines = data.split('\n')
        # Processa cada linha
        result = {}
        for line in lines:
            if ':' in line:
                key, value = line.split(':', 1)
                result[key.strip()] = value.strip()
        return result
    except Exception as e:
        print(f"Erro ao formatar dados serial: {e}")
        return None

def validate_ocr_result(result, confidence_threshold=OCR_CONFIDENCE_THRESHOLD):
    """Valida o resultado do OCR baseado no nível de confiança."""
    if not result:
        return False
    
    # Verifica se há pelo menos um resultado com confiança acima do threshold
    for detection in result:
        if detection[2] >= confidence_threshold:
            return True
    return False

def format_product_info(product):
    """Formata as informações do produto para exibição."""
    if not product:
        return None
    
    return {
        'nome': product.get('nome', ''),
        'registro': product.get('registro', ''),
        'quantidade': f"{product.get('quantidade', 0)} {product.get('medida', '')}",
        'validade': product.get('validade', ''),
        'temperatura': f"{product.get('temperatura', 0)}°C" if product.get('temperatura') is not None else 'N/A',
        'umidade': f"{product.get('umidade', 0)}%" if product.get('umidade') is not None else 'N/A',
        'ultima_atualizacao': product.get('ultima_atualizacao', ''),
        'imagem_path': product.get('imagem_path', ''),
        'pdf_path': product.get('pdf_path', '')
    } 