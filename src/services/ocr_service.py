"""
Serviço OCR
==========

Este módulo contém o serviço principal de OCR que orquestra
a extração de texto de imagens e processamento dos dados.
"""

import os
import cv2
import numpy as np
from typing import Dict, Any, Optional, Tuple
from PyQt5.QtWidgets import QApplication

from .ocr_processors import OCRProcessor
from .ocr_extractors import (
    extract_nome, extract_quantidade_and_medida, 
    extract_registry_number, extract_expiration_date, extract_all_medicine_info
)
from ..utils.logger import get_logger

class OCRService:
    """Serviço principal de OCR."""
    
    def __init__(self):
        """Inicializa o serviço OCR."""
        self.processor = OCRProcessor()
        self.logger = get_logger(__name__)
        self.initialized = False
        
    def initialize(self) -> bool:
        """Inicializa o serviço OCR."""
        try:
            if self.processor.initialize():
                self.initialized = True
                self.logger.info("Serviço OCR inicializado com sucesso")
                return True
            else:
                self.logger.error("Falha ao inicializar processador OCR")
                return False
        except Exception as e:
            self.logger.error(f"Erro ao inicializar serviço OCR: {str(e)}")
            return False

    def finalize(self) -> None:
        """Libera os recursos do serviço OCR."""
        try:
            if self.processor:
                self.processor.finalize()
            self.initialized = False
            self.logger.info("Serviço OCR finalizado e recursos liberados.")
        except Exception as e:
            self.logger.error(f"Erro ao finalizar serviço OCR: {str(e)}")

    def extract_text_from_image(self, image_path: str, parent_widget=None) -> Dict[str, Any]:
        """
        Extrai texto de uma imagem e processa os dados extraídos.
        
        Args:
            image_path: Caminho da imagem
            parent_widget: Widget pai para mostrar diálogos
            
        Returns:
            Dicionário com os dados extraídos
        """
        try:
            # Carrega e pré-processa a imagem
            image = cv2.imread(image_path)
            if image is None:
                raise ValueError(f"Não foi possível carregar a imagem: {image_path}")
            
            # Pré-processamento
            processed_image = self.processor.preprocess_image(image)
            
            # Extração de texto
            text = self.processor.extract_text(processed_image)
            
            if not text or not text.strip():
                return {
                    'nome': '',
                    'quantidade': '',
                    'medida': '',
                    'registro': '',
                    'validade': '',
                    'texto_extraido': '',
                    'erro': 'Nenhum texto foi extraído da imagem'
                }
            
            # Carrega palavras-chave de medicamentos
            medicine_keywords = self._load_medicine_keywords()
            
            # Extração completa de todos os campos
            extracted_data = extract_all_medicine_info(text, medicine_keywords)
            
            # Se encontrou múltiplos nomes, mostra diálogo de escolha
            nomes_encontrados = extracted_data.get('nomes_encontrados', [])
            if len(nomes_encontrados) > 1 and parent_widget:
                from ..ui.dialogs import MedicineChoiceDialog
                dialog = MedicineChoiceDialog(nomes_encontrados, parent_widget)
                if dialog.exec_() == dialog.Accepted:
                    extracted_data['nome'] = dialog.get_selected_medicine()
                else:
                    # Usuário cancelou, usa o primeiro
                    extracted_data['nome'] = nomes_encontrados[0] if nomes_encontrados else ''
            
            return {
                'nome': extracted_data.get('nome', ''),
                'quantidade': extracted_data.get('quantidade', ''),
                'medida': extracted_data.get('medida', ''),
                'registro': extracted_data.get('registro', ''),
                'validade': extracted_data.get('validade', ''),
                'fabricante': extracted_data.get('fabricante', ''),
                'concentracao': extracted_data.get('concentracao', ''),
                'apresentacao': extracted_data.get('apresentacao', ''),
                'texto_extraido': text,
                'nomes_encontrados': nomes_encontrados,
                'erro': None
            }
            
        except Exception as e:
            self.logger.error(f"Erro na extração OCR: {str(e)}")
            return {
                'nome': '',
                'quantidade': '',
                'medida': '',
                'registro': '',
                'validade': '',
                'fabricante': '',
                'concentracao': '',
                'apresentacao': '',
                'texto_extraido': '',
                'erro': f"Erro na extração: {str(e)}"
            }

    def _load_medicine_keywords(self) -> list:
        """Carrega as palavras-chave de medicamentos."""
        # Lista básica de medicamentos comuns
        return [
            "Paracetamol", "Dipirona", "Ibuprofeno", "Aspirina", "Omeprazol",
            "Losartana", "Amlodipina", "Metformina", "Glimepirida", "Insulina",
            "Amoxicilina", "Azitromicina", "Ciprofloxacino", "Doxiciclina",
            "Prednisona", "Dexametasona", "Hidrocortisona", "Betametasona",
            "Furosemida", "Hidroclorotiazida", "Espironolactona",
            "Sinvastatina", "Atorvastatina", "Rosuvastatina",
            "Atenolol", "Propranolol", "Carvedilol", "Metoprolol",
            "Captopril", "Enalapril", "Lisinopril", "Ramipril",
            "Warfarina", "AAS", "Clopidogrel", "Ticlopidina",
            "Diazepam", "Alprazolam", "Lorazepam", "Clonazepam",
            "Fluoxetina", "Sertralina", "Escitalopram", "Paroxetina",
            "Risperidona", "Olanzapina", "Quetiapina", "Aripiprazol"
        ]