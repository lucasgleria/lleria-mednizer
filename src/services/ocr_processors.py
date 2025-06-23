"""
Processadores OCR
================

Este módulo contém os processadores de OCR que lidam com
pré-processamento de imagem e extração de texto.
"""

import cv2
import numpy as np
from typing import Optional
import threading
import time

from .ocr_engines import MultiOCREngine, create_default_multi_engine
from ..utils.logger import get_logger

class OCRProcessor:
    """Processador OCR com suporte a múltiplos engines."""
    
    def __init__(self, multi_engine: Optional[MultiOCREngine] = None):
        """
        Inicializa o processador OCR.
        
        Args:
            multi_engine: Engine multi-OCR opcional. Se None, cria um padrão.
        """
        self.logger = get_logger(__name__)
        self.multi_engine = multi_engine or create_default_multi_engine()
        self.initialized = False
        
    def initialize(self) -> bool:
        """Inicializa o processador OCR."""
        try:
            if self.multi_engine.initialize():
                self.initialized = True
                self.logger.info("Processador OCR inicializado com sucesso")
                return True
            else:
                self.logger.error("Falha ao inicializar engines OCR")
                return False
        except Exception as e:
            self.logger.error(f"Erro ao inicializar processador OCR: {str(e)}")
            return False
    
    def preprocess_image(self, image: np.ndarray) -> np.ndarray:
        """
        Pré-processa uma imagem para melhorar a extração de texto.
        
        Args:
            image: Imagem de entrada (BGR)
            
        Returns:
            Imagem pré-processada
        """
        try:
            # Converte para escala de cinza
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Redimensiona se muito grande ou pequena
            height, width = gray.shape
            if height > 2000 or width > 2000:
                scale = min(2000/height, 2000/width)
                new_height = int(height * scale)
                new_width = int(width * scale)
                gray = cv2.resize(gray, (new_width, new_height))
            elif height < 100 or width < 100:
                scale = max(100/height, 100/width)
                new_height = int(height * scale)
                new_width = int(width * scale)
                gray = cv2.resize(gray, (new_width, new_height))
            
            # Aplica filtro bilateral para reduzir ruído mantendo bordas
            denoised = cv2.bilateralFilter(gray, 9, 75, 75)
            
            # Aplica equalização de histograma para melhorar contraste
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
            enhanced = clahe.apply(denoised)
            
            # Aplica threshold adaptativo
            thresh = cv2.adaptiveThreshold(
                enhanced, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                cv2.THRESH_BINARY, 11, 2
            )
            
            # Aplica morfologia para limpar
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
            cleaned = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
            
            return cleaned
            
        except Exception as e:
            self.logger.error(f"Erro no pré-processamento: {str(e)}")
            return image
    
    def extract_text(self, image: np.ndarray, timeout: int = 30) -> str:
        """
        Extrai texto de uma imagem usando múltiplos engines OCR.
        
        Args:
            image: Imagem pré-processada
            timeout: Timeout em segundos para cada engine
            
        Returns:
            Texto extraído (melhor resultado)
        """
        if not self.initialized:
            self.logger.error("Processador OCR não inicializado")
            return ""
        
        try:
            # Extrai texto usando todos os engines disponíveis
            results = self._extract_with_timeout(image, timeout)
            
            if not results:
                self.logger.warning("Nenhum engine OCR retornou resultados")
                return ""
            
            # Seleciona o melhor resultado
            best_text = self.multi_engine.get_best_result(results)
            
            self.logger.info(f"Extraído texto usando {len(results)} engines")
            for engine_name, text in results.items():
                self.logger.debug(f"{engine_name}: {text[:100]}...")
            
            return best_text
            
        except Exception as e:
            self.logger.error(f"Erro na extração de texto: {str(e)}")
            return ""
    
    def _extract_with_timeout(self, image: np.ndarray, timeout: int) -> dict:
        """Extrai texto com timeout para cada engine."""
        results = {}
        
        for engine in self.multi_engine.engines:
            if not engine.initialized:
                continue
                
            try:
                # Executa extração em thread separada com timeout
                result = {'text': '', 'error': None}
                
                def extract():
                    try:
                        result['text'] = engine.extract_text(image)
                    except Exception as e:
                        result['error'] = str(e)
                
                thread = threading.Thread(target=extract)
                thread.start()
                thread.join(timeout)
                
                if thread.is_alive():
                    self.logger.warning(f"Timeout no engine {engine.name}")
                    continue
                
                if result['error']:
                    self.logger.error(f"Erro no engine {engine.name}: {result['error']}")
                    continue
                
                if result['text'].strip():
                    results[engine.name] = result['text']
                    
            except Exception as e:
                self.logger.error(f"Erro ao executar engine {engine.name}: {str(e)}")
        
        return results
    
    def get_available_engines(self) -> list:
        """Retorna lista de engines disponíveis."""
        return [engine.name for engine in self.multi_engine.engines if engine.initialized]
    
    def get_engine_results(self, image: np.ndarray) -> dict:
        """
        Retorna resultados de todos os engines para comparação.
        
        Args:
            image: Imagem para processar
            
        Returns:
            Dicionário com resultados de cada engine
        """
        if not self.initialized:
            return {}
        
        try:
            preprocessed = self.preprocess_image(image)
            return self._extract_with_timeout(preprocessed, 30)
        except Exception as e:
            self.logger.error(f"Erro ao obter resultados dos engines: {str(e)}")
            return {}
    
    def finalize(self):
        """Finaliza o processador OCR."""
        try:
            self.multi_engine.finalize()
            self.initialized = False
            self.logger.info("Processador OCR finalizado")
        except Exception as e:
            self.logger.error(f"Erro ao finalizar processador OCR: {str(e)}") 