"""
Módulo de Extração de Dados de Texto com OCR
===========================================

Este módulo contém funções para extrair informações específicas
de um texto bruto obtido através de OCR.
"""
import re
import threading
import time
import difflib
from typing import Optional, Tuple, List, Dict, Any
from src.utils.logger import get_logger
from src.config.constants import MEDICINE_KEYWORDS, MEDIDA_KEYWORDS

logger = get_logger(__name__)

def normalize_nome(nome: str) -> str:
    """Normaliza o nome do medicamento (capitalização, remoção de espaços extras)."""
    if not nome:
        return ''
    return ' '.join(nome.strip().title().split())

def normalize_medida(medida: str) -> str:
    """Normaliza a unidade de medida para o padrão do sistema."""
    if not medida:
        return ''
    medida = medida.lower().strip()
    mapping = {
        'comp': 'comprimidos', 'comprlmidos': 'comprimidos', 'caps': 'cápsulas', 'capsulas': 'cápsulas',
        'drág': 'drágeas', 'drageas': 'drágeas', 'ml': 'ml', 'mg': 'mg', 'g': 'g', 'l': 'l', 'mcg': 'mcg',
        'unid': 'unidades', 'unidades': 'unidades', 'sachê': 'sachês', 'sache': 'sachês',
        'amp': 'ampolas', 'ampolas': 'ampolas', 'frasco': 'frascos', 'frascos': 'frascos',
        'gota': 'gotas', 'gotas': 'gotas', 'spray': 'spray', 'adesivo': 'adesivos', 'adesivos': 'adesivos',
        'sup': 'supositórios', 'supositórios': 'supositórios', 'envelope': 'envelopes', 'envelopes': 'envelopes',
        'seringa': 'seringas', 'seringas': 'seringas', 'bisnaga': 'bisnagas', 'bisnagas': 'bisnagas',
        'flaconete': 'flaconetes', 'flaconetes': 'flaconetes'
    }
    return mapping.get(medida, medida)

def extract_nome(text: str, medicine_keywords, timeout=5, max_attempts=3) -> list:
    """
    Extrai o nome do medicamento usando a técnica do original:
    divide palavras-chave em palavras individuais e verifica se todas estão presentes.
    Retorna uma lista de resultados encontrados.
    """
    result = {'nomes': []}
    def run():
        resultados = []
        
        # Técnica do original: divide cada palavra-chave e verifica se todas estão presentes
        for palavra_chave in medicine_keywords:
            palavras = re.split(r'[\s\n]+', palavra_chave.lower())
            encontradas = all(p.lower() in text.lower() for p in palavras)
            if encontradas:
                resultados.append(palavra_chave.capitalize())
        
        if resultados:
            result['nomes'] = resultados
            return
        
        # Fallback: busca por palavras-chave simples
        for keyword in medicine_keywords:
            if keyword.lower() in text.lower():
                result['nomes'] = [normalize_nome(keyword)]
                return
        
        # Fallback: primeira linha razoável
        lines = text.split('\n')
        for line in lines:
            if len(line.strip()) > 3 and len(line.strip()) < 50:
                if re.match(r'^[A-Za-zÀ-ÿ\s\-\.]+$', line.strip()):
                    result['nomes'] = [normalize_nome(line)]
                    return
        
        # Fallback: maior palavra
        words = text.split()
        if words:
            result['nomes'] = [normalize_nome(max(words, key=len))]
    
    for attempt in range(max_attempts):
        thread = threading.Thread(target=run)
        thread.start()
        thread.join(timeout)
        if result['nomes']:
            return result['nomes']
    return []

def extract_quantidade_and_medida(text: str, timeout=5, max_attempts=3) -> tuple:
    """
    Extrai quantidade e medida usando regex mais simples baseada no original.
    """
    result = {'quantidade': None, 'medida': None}
    def run():
        # Usar medida_keywords do constants.py (apenas unidades: g, mg, ml, etc.)
        
        # Regex mais simples do original
        padrao = r"(\d+\s*(" + "|".join(MEDIDA_KEYWORDS) + r")\b)"
        resultado = re.findall(padrao, text, flags=re.IGNORECASE)
        
        if resultado:
            # Extrair a primeira ocorrência
            quantidade_medida = resultado[0][0]
            # Dividir quantidade da medida
            partes = re.split(r"\s*(" + "|".join(MEDIDA_KEYWORDS) + r")\b", quantidade_medida, flags=re.IGNORECASE)
            quantidade = partes[0].strip() if len(partes) > 0 else ""
            medida = partes[1].strip().lower() if len(partes) > 1 else ""
            
            if quantidade and medida:
                result['quantidade'] = quantidade
                result['medida'] = normalize_medida(medida)
                return
        
        # Fallback: procura por palavras-chave de apresentação
        presentation_keywords = ['comprimidos', 'cápsulas', 'drágeas', 'sachês', 'unidades', 'flaconetes', 'bisnagas', 'frascos', 'ampolas', 'gotas', 'spray', 'adesivos', 'supositórios', 'envelopes', 'seringas']
        for keyword in presentation_keywords:
            if keyword.lower() in text.lower():
                result['quantidade'] = '1'
                result['medida'] = normalize_medida(keyword)
                return
        
        # Fallback: padrões com erros de OCR
        ocr_error_patterns = [
            r'(comprlmidos|comprlmidos|comprlmidos|comprlmidos)',
            r'(capsulas|capsulas|capsulas)',
            r'(drageas|drageas|drageas)',
        ]
        for pattern in ocr_error_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                result['quantidade'] = '1'
                result['medida'] = normalize_medida(match.group(1))
                return
    
    for attempt in range(max_attempts):
        thread = threading.Thread(target=run)
        thread.start()
        thread.join(timeout)
        if result['quantidade'] and result['medida']:
            return result['quantidade'], result['medida']
    return None, None

def extract_medicine_name(text: str) -> Optional[str]:
    """
    Extrai o nome de um medicamento do texto, procurando por palavras-chave.
    """
    try:
        # Lógica melhorada: procura por linhas que contenham palavras-chave de medicamentos
        lines = text.split('\n')
        
        # Primeiro, tenta encontrar uma linha que contenha palavras-chave
        for line in lines:
            line_lower = line.lower().strip()
            for keyword in MEDICINE_KEYWORDS:
                if keyword.lower() in line_lower:
                    # Retorna a linha limpa e capitalizada
                    return line.strip().title()
        
        # Se não encontrar palavras-chave, tenta a primeira linha que pareça um nome
        for line in lines:
            line = line.strip()
            if len(line) > 3 and len(line) < 50:  # Linha com tamanho razoável
                # Verifica se contém apenas letras, espaços e alguns caracteres especiais
                if re.match(r'^[A-Za-zÀ-ÿ\s\-\.]+$', line):
                    return line.title()
        
        # Terceira tentativa: procura por padrões comuns de nomes de medicamentos
        # Remove espaços extras e junta o texto
        clean_text = re.sub(r'\s+', ' ', text.strip())
        
        # Padrões para nomes comuns de medicamentos
        medicine_patterns = [
            r'([A-Za-zÀ-ÿ]+(?:\s+[A-Za-zÀ-ÿ]+){0,4})',  # Palavras consecutivas
            r'(dordecabeça|dordecabega|dordecabeca)',  # Dor de cabeça (com erros de OCR)
            r'(paracetamol|acetaminofeno|dipirona|ibuprofeno)',  # Analgésicos comuns
            r'(aspirina|ácido acetilsalicílico)',  # Aspirina
            r'(vitamina\s+[A-Z])',  # Vitaminas
        ]
        
        for pattern in medicine_patterns:
            match = re.search(pattern, clean_text, re.IGNORECASE)
            if match:
                return match.group(1).title()
        
        return None
    except Exception as e:
        logger.error(f"Erro ao extrair nome do medicamento: {e}", exc_info=True)
        return None

def extract_registry_number(text: str) -> Optional[str]:
    """
    Extrai o número de registro (padrão Anvisa) do texto usando regex.
    Ex: MS 1.1234.5678.910-1
    """
    try:
        # Padrões melhorados para números de registro
        patterns = [
            r'reg\.?\s*m\.?s\.?:?\s*n?°?[:\s]*(\d{1,2}\.\d{4}\.\d{4}\.\d{3}-\d{1})',
            r'm\.?s\.?:?\s*n?°?[:\s]*(\d{1,2}\.\d{4}\.\d{4}\.\d{3}-\d{1})',
            r'(\d{1,2}\.\d{4}\.\d{4}\.\d{3}-\d{1})',
            r'registro[:\s]*([A-Z]{2}\d{1,4}\d{1,4}\d{1,4})',
            r'(\d{13})',  # Caso o número venha sem formatação
            r'reg\.?\s*(\d{1,2}\.\d{4}\.\d{4}\.\d{3})',  # Sem o dígito verificador
            r'(\d{1,2}\.\d{4}\.\d{4}\.\d{3})',  # Sem o dígito verificador
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                reg = match.group(1)
                # Se for um número de 13 dígitos, formata
                if len(reg) == 13 and reg.isdigit():
                    return f"{reg[0]}.{reg[1:5]}.{reg[5:9]}.{reg[9:12]}-{reg[12]}"
                # Se for um número sem formatação mas com 12 dígitos, adiciona formatação
                elif len(reg) == 12 and reg.replace('.', '').isdigit():
                    reg_clean = reg.replace('.', '')
                    return f"{reg_clean[0]}.{reg_clean[1:5]}.{reg_clean[5:9]}.{reg_clean[9:12]}-?"
                return reg
        return None
    except Exception as e:
        logger.error(f"Erro ao extrair número de registro: {e}", exc_info=True)
        return None

def extract_quantity_and_measure(text: str) -> Tuple[Optional[str], Optional[str]]:
    """
    Extrai a quantidade e a unidade de medida do texto.
    """
    try:
        # Padrões melhorados para quantidade e medida
        patterns = [
            r'(\d+[\.,]?\d*)\s*(mg|g|ml|l|comprimidos|capsulas|cápsulas|drageas|drágeas|sache|sachê|unidades|flaconetes|bisnaga|frasco|ampolas|gotas|spray|adesivos|supositórios|envelopes|seringas)',
            r'(\d+[\.,]?\d*)\s*(mg|g|ml|l|mcg|microgramas|gramas|mililitros|litros)',
            r'(\d+[\.,]?\d*)\s*(comp|caps|drág|sach|unid|flac|bisn|fras|amp|gota|spray|ades|sup|env|ser)',
            # Padrões para capturar com erros de OCR
            r'(comprlmidos|comprlmidos|comprlmidos|comprlmidos)',  # Comprimidos com erros
            r'(capsulas|capsulas|capsulas)',  # Cápsulas com erros
            r'(drageas|drageas|drageas)',  # Drágeas com erros
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                if len(match.groups()) == 2:
                    quantity = match.group(1).replace(',', '.')
                    measure = match.group(2).lower()
                else:
                    # Se só encontrou a medida (sem quantidade), assume quantidade padrão
                    quantity = "1"
                    measure = match.group(1).lower()
                
                # Normaliza algumas medidas
                measure_mapping = {
                    'comp': 'comprimidos',
                    'caps': 'cápsulas',
                    'drág': 'drágeas',
                    'sach': 'sachês',
                    'unid': 'unidades',
                    'flac': 'flaconetes',
                    'bisn': 'bisnagas',
                    'fras': 'frascos',
                    'amp': 'ampolas',
                    'gota': 'gotas',
                    'ades': 'adesivos',
                    'sup': 'supositórios',
                    'env': 'envelopes',
                    'ser': 'seringas',
                    'comprlmidos': 'comprimidos',
                    'capsulas': 'cápsulas',
                    'drageas': 'drágeas'
                }
                
                if measure in measure_mapping:
                    measure = measure_mapping[measure]
                
                return quantity, measure
        
        # Se não encontrou padrão específico, procura por palavras-chave de apresentação
        presentation_keywords = ['comprimidos', 'cápsulas', 'drágeas', 'sachês', 'unidades', 'flaconetes', 'bisnagas', 'frascos', 'ampolas', 'gotas', 'spray', 'adesivos', 'supositórios', 'envelopes', 'seringas']
        
        for keyword in presentation_keywords:
            if keyword.lower() in text.lower():
                return "1", keyword
        
        return None, None
    except Exception as e:
        logger.error(f"Erro ao extrair quantidade e medida: {e}", exc_info=True)
        return None, None

def extract_expiration_date(text: str) -> Optional[str]:
    """
    Extrai a data de validade do texto (padrões DD/MM/AAAA, MM/AAAA, etc.).
    """
    try:
        # Padrões melhorados para data de validade
        patterns = [
            r'val[:\.\s]*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'val[:\.\s]*(\d{1,2}/\d{4})',
            r'validade[:\.\s]*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'validade[:\.\s]*(\d{1,2}/\d{4})',
            r'venc[:\.\s]*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'venc[:\.\s]*(\d{1,2}/\d{4})',
            r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',  # Qualquer data no formato DD/MM/AAAA
            r'(\d{1,2}/\d{4})',  # Qualquer data no formato MM/AAAA
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                date_str = match.group(1)
                # Normaliza o formato da data
                date_str = date_str.replace('-', '/')
                return date_str
        return None
    except Exception as e:
        logger.error(f"Erro ao extrair data de validade: {e}", exc_info=True)
        return None

def extract_fabricante(text: str, timeout=5, max_attempts=3) -> str:
    """
    Extrai o nome do fabricante do medicamento.
    """
    result = {'fabricante': ''}
    
    def run():
        # Palavras-chave comuns de fabricantes
        fabricantes = [
            "EMS", "Neo Química", "Aché", "Eurofarma", "Cristália", "Libbs",
            "Sanofi", "Pfizer", "Novartis", "Roche", "Merck", "Bayer",
            "Johnson & Johnson", "GSK", "AstraZeneca", "Eli Lilly",
            "Takeda", "Boehringer", "Abbott", "Bristol-Myers", "Amgen"
        ]
        
        # Busca por fabricantes conhecidos
        for fabricante in fabricantes:
            if fabricante.lower() in text.lower():
                result['fabricante'] = fabricante
                return
        
        # Busca por padrões de fabricante (geralmente em maiúsculas)
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if len(line) > 3 and len(line) < 50:
                # Verifica se a linha tem muitas maiúsculas (característica de nomes de empresas)
                upper_count = sum(1 for c in line if c.isupper())
                if upper_count > len(line) * 0.6 and not any(char.isdigit() for char in line):
                    # Verifica se não é um medicamento conhecido
                    if not any(med in line.lower() for med in ["mg", "ml", "comprimido", "cápsula", "solução"]):
                        result['fabricante'] = line
                        return
        
        # Fallback: busca por padrões de endereço/contato
        for line in lines:
            if any(keyword in line.lower() for keyword in ["ltda", "s.a", "indústria", "laboratório"]):
                result['fabricante'] = line.strip()
                return
    
    for attempt in range(max_attempts):
        thread = threading.Thread(target=run)
        thread.start()
        thread.join(timeout)
        if result['fabricante']:
            return result['fabricante']
    return ''

def extract_concentracao(text: str, timeout=5, max_attempts=3) -> str:
    """
    Extrai a concentração do medicamento.
    """
    result = {'concentracao': ''}
    
    def run():
        # Regex para concentração (ex: 500mg, 10mg/ml, 2.5mg)
        import re
        
        # Padrões de concentração
        patterns = [
            r'(\d+(?:[,.]\d+)?)\s*(mg|g|mcg|μg|ml|l|ui|u)\s*(?:por\s*(ml|g|ml))?',
            r'(\d+(?:[,.]\d+)?)\s*(mg|g|mcg|μg|ml|l|ui|u)\s*/\s*(ml|g|ml)',
            r'concentração[:\s]*(\d+(?:[,.]\d+)?)\s*(mg|g|mcg|μg|ml|l|ui|u)',
            r'(\d+(?:[,.]\d+)?)\s*(mg|g|mcg|μg|ml|l|ui|u)\s*(?:de\s+concentração)?'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                # Pega o primeiro match
                match = matches[0]
                if len(match) >= 2:
                    result['concentracao'] = f"{match[0]}{match[1]}"
                    return
        
        # Fallback: busca por números seguidos de unidades
        words = text.split()
        for i, word in enumerate(words):
            if re.match(r'^\d+(?:[,.]\d+)?$', word) and i + 1 < len(words):
                next_word = words[i + 1].lower()
                if any(unit in next_word for unit in ['mg', 'g', 'mcg', 'ml', 'l', 'ui', 'u']):
                    result['concentracao'] = f"{word}{next_word}"
                    return
    
    for attempt in range(max_attempts):
        thread = threading.Thread(target=run)
        thread.start()
        thread.join(timeout)
        if result['concentracao']:
            return result['concentracao']
    return ''

def extract_apresentacao(text: str, timeout=5, max_attempts=3) -> str:
    """
    Extrai a apresentação do medicamento (comprimido, cápsula, etc.).
    """
    result = {'apresentacao': ''}
    
    def run():
        # Palavras-chave de apresentação
        apresentacoes = {
            'comprimido': ['comprimido', 'comprimidos', 'comp', 'tab', 'tablet'],
            'cápsula': ['cápsula', 'cápsulas', 'caps', 'capsule'],
            'solução': ['solução', 'soluções', 'sol', 'solution'],
            'suspensão': ['suspensão', 'suspensões', 'susp'],
            'injetável': ['injetável', 'injetáveis', 'inj', 'injection'],
            'creme': ['creme', 'cremes', 'cream'],
            'pomada': ['pomada', 'pomadas', 'ointment'],
            'gel': ['gel', 'gels'],
            'spray': ['spray', 'sprays'],
            'gotas': ['gotas', 'drops'],
            'xarope': ['xarope', 'syrup'],
            'pó': ['pó', 'pós', 'powder']
        }
        
        text_lower = text.lower()
        
        # Busca por palavras-chave de apresentação
        for apresentacao, keywords in apresentacoes.items():
            for keyword in keywords:
                if keyword in text_lower:
                    result['apresentacao'] = apresentacao
                    return
        
        # Fallback: busca por padrões de texto
        if any(word in text_lower for word in ['oral', 'via oral']):
            result['apresentacao'] = 'comprimido'
        elif any(word in text_lower for word in ['parenteral', 'injetável']):
            result['apresentacao'] = 'injetável'
        elif any(word in text_lower for word in ['tópico', 'pele']):
            result['apresentacao'] = 'creme'
    
    for attempt in range(max_attempts):
        thread = threading.Thread(target=run)
        thread.start()
        thread.join(timeout)
        if result['apresentacao']:
            return result['apresentacao']
    return ''

def extract_all_medicine_info(text: str, medicine_keywords, timeout=5, max_attempts=3) -> dict:
    """
    Extrai todas as informações do medicamento de uma vez.
    Retorna um dicionário com todos os campos extraídos.
    """
    result = {
        'nome': '',
        'quantidade': '',
        'medida': '',
        'registro': '',
        'validade': '',
        'fabricante': '',
        'concentracao': '',
        'apresentacao': '',
        'texto_extraido': text
    }
    
    # Extrai cada campo
    nomes_encontrados = extract_nome(text, medicine_keywords, timeout, max_attempts)
    result['nome'] = nomes_encontrados[0] if nomes_encontrados else ''
    
    quantidade, medida = extract_quantidade_and_medida(text, timeout, max_attempts)
    result['quantidade'] = quantidade
    result['medida'] = medida
    
    result['registro'] = extract_registry_number(text)
    result['validade'] = extract_expiration_date(text)
    result['fabricante'] = extract_fabricante(text, timeout, max_attempts)
    result['concentracao'] = extract_concentracao(text, timeout, max_attempts)
    result['apresentacao'] = extract_apresentacao(text, timeout, max_attempts)
    
    return result

def validate_nome_ocr(nome: str, medicine_keywords) -> str:
    """
    Valida o nome extraído do OCR comparando com a lista de medicamentos.
    Se não encontrar igual, retorna o mais próximo (fuzzy matching).
    """
    if not nome:
        return ''
    nome_norm = normalize_nome(nome)
    # Busca exata
    for med in medicine_keywords:
        if nome_norm.lower() == med.lower():
            return med
    # Busca fuzzy
    sugestoes = difflib.get_close_matches(nome_norm, medicine_keywords, n=1, cutoff=0.7)
    if sugestoes:
        return sugestoes[0]
    return nome_norm 