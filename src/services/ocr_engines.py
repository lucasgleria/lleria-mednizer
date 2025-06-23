"""
Engines OCR
==========

Este módulo contém as implementações de diferentes engines OCR
que podem ser utilizados pelo sistema.
"""

import cv2
import numpy as np
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
import threading
import time

try:
    import easyocr
    EASYOCR_AVAILABLE = True
except ImportError:
    EASYOCR_AVAILABLE = False

try:
    import pytesseract
    from PIL import Image
    TESSERACT_AVAILABLE = True
except ImportError:
    TESSERACT_AVAILABLE = False

try:
    from paddleocr import PaddleOCR
    PADDLEOCR_AVAILABLE = True
except ImportError:
    PADDLEOCR_AVAILABLE = False

from ..utils.logger import get_logger

class OCREngine(ABC):
    """Interface base para engines OCR."""
    
    def __init__(self, name: str):
        self.name = name
        self.logger = get_logger(__name__)
        self.initialized = False
        
    @abstractmethod
    def initialize(self) -> bool:
        """Inicializa o engine OCR."""
        pass
        
    @abstractmethod
    def extract_text(self, image: np.ndarray) -> str:
        """Extrai texto de uma imagem."""
        pass
        
    @abstractmethod
    def finalize(self):
        """Finaliza o engine OCR."""
        pass

class EasyOCREngine(OCREngine):
    """Engine OCR usando EasyOCR."""
    
    def __init__(self):
        super().__init__("EasyOCR")
        self.reader = None
        
    def initialize(self) -> bool:
        """Inicializa o EasyOCR."""
        try:
            if not EASYOCR_AVAILABLE:
                self.logger.error("EasyOCR não está disponível")
                return False
                
            self.reader = easyocr.Reader(['pt', 'en'], gpu=False)
            self.initialized = True
            self.logger.info("EasyOCR inicializado com sucesso")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao inicializar EasyOCR: {str(e)}")
            return False
            
    def extract_text(self, image: np.ndarray) -> str:
        """Extrai texto usando EasyOCR."""
        if not self.initialized:
            return ""
            
        try:
            results = self.reader.readtext(image)
            text_parts = []
            
            for (bbox, text, confidence) in results:
                if confidence > 0.5:  # Filtro de confiança
                    text_parts.append(text.strip())
                    
            return " ".join(text_parts)
        except Exception as e:
            self.logger.error(f"Erro na extração EasyOCR: {str(e)}")
            return ""
            
    def finalize(self):
        """Finaliza o EasyOCR."""
        self.reader = None
        self.initialized = False

class TesseractEngine(OCREngine):
    """Engine OCR usando Tesseract."""
    
    def __init__(self):
        super().__init__("Tesseract")
        
    def initialize(self) -> bool:
        """Inicializa o Tesseract."""
        try:
            if not TESSERACT_AVAILABLE:
                self.logger.error("Tesseract não está disponível")
                return False
                
            # Testa se o Tesseract está instalado
            pytesseract.get_tesseract_version()
            self.initialized = True
            self.logger.info("Tesseract inicializado com sucesso")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao inicializar Tesseract: {str(e)}")
            return False
            
    def extract_text(self, image: np.ndarray) -> str:
        """Extrai texto usando Tesseract."""
        if not self.initialized:
            return ""
            
        try:
            # Converte para PIL Image
            pil_image = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
            
            # Configurações do Tesseract
            config = '--oem 3 --psm 6 -l por+eng'
            
            text = pytesseract.image_to_string(pil_image, config=config)
            return text.strip()
        except Exception as e:
            self.logger.error(f"Erro na extração Tesseract: {str(e)}")
            return ""
            
    def finalize(self):
        """Finaliza o Tesseract."""
        self.initialized = False

class PaddleOCREngine(OCREngine):
    """Engine OCR usando PaddleOCR."""
    
    def __init__(self):
        super().__init__("PaddleOCR")
        self.ocr = None
        
    def initialize(self) -> bool:
        """Inicializa o PaddleOCR."""
        try:
            if not PADDLEOCR_AVAILABLE:
                self.logger.error("PaddleOCR não está disponível")
                return False
                
            self.ocr = PaddleOCR(use_angle_cls=True, lang='pt')
            self.initialized = True
            self.logger.info("PaddleOCR inicializado com sucesso")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao inicializar PaddleOCR: {str(e)}")
            return False
            
    def extract_text(self, image: np.ndarray) -> str:
        """Extrai texto usando PaddleOCR."""
        if not self.initialized:
            return ""
            
        try:
            results = self.ocr.ocr(image, cls=True)
            text_parts = []
            
            if results and results[0]:
                for line in results[0]:
                    if line and len(line) >= 2:
                        text = line[1][0]  # PaddleOCR retorna (bbox, (text, confidence))
                        confidence = line[1][1]
                        if confidence > 0.5:  # Filtro de confiança
                            text_parts.append(text.strip())
                            
            return " ".join(text_parts)
        except Exception as e:
            self.logger.error(f"Erro na extração PaddleOCR: {str(e)}")
            return ""
            
    def finalize(self):
        """Finaliza o PaddleOCR."""
        self.ocr = None
        self.initialized = False

class MultiOCREngine:
    """Engine que combina múltiplos engines OCR para melhor precisão."""
    
    def __init__(self, engines: List[OCREngine] = None):
        self.engines = engines or []
        self.logger = get_logger(__name__)
        
    def add_engine(self, engine: OCREngine):
        """Adiciona um engine OCR."""
        self.engines.append(engine)
        
    def initialize(self) -> bool:
        """Inicializa todos os engines."""
        success_count = 0
        for engine in self.engines:
            if engine.initialize():
                success_count += 1
                
        self.logger.info(f"Inicializados {success_count}/{len(self.engines)} engines OCR")
        return success_count > 0
        
    def extract_text(self, image: np.ndarray) -> Dict[str, str]:
        """Extrai texto usando todos os engines disponíveis."""
        results = {}
        
        for engine in self.engines:
            if engine.initialized:
                try:
                    text = engine.extract_text(image)
                    if text.strip():
                        results[engine.name] = text
                except Exception as e:
                    self.logger.error(f"Erro no engine {engine.name}: {str(e)}")
                    
        return results
        
    def get_best_result(self, results: Dict[str, str]) -> str:
        """Seleciona o melhor resultado baseado em heurísticas."""
        if not results:
            return ""
            
        # Se só tem um resultado, retorna ele
        if len(results) == 1:
            return list(results.values())[0]
            
        # Heurísticas para escolher o melhor resultado
        best_result = ""
        best_score = 0
        
        for engine_name, text in results.items():
            score = self._calculate_text_score(text)
            if score > best_score:
                best_score = score
                best_result = text
                
        return best_result
        
    def _calculate_text_score(self, text: str) -> float:
        """Calcula um score para o texto baseado em heurísticas."""
        if not text:
            return 0
            
        score = 0
        
        # Pontua por comprimento razoável
        if 10 <= len(text) <= 500:
            score += 10
            
        # Pontua por ter palavras com comprimento razoável
        words = text.split()
        good_words = sum(1 for word in words if 2 <= len(word) <= 20)
        if words:
            score += (good_words / len(words)) * 20
            
        # Pontua por ter caracteres alfanuméricos
        alphanumeric = sum(1 for char in text if char.isalnum())
        if text:
            score += (alphanumeric / len(text)) * 15
            
        # Pontua por ter espaços (indica palavras separadas)
        spaces = text.count(' ')
        score += min(spaces * 2, 20)
        
        return score
        
    def finalize(self):
        """Finaliza todos os engines."""
        for engine in self.engines:
            try:
                engine.finalize()
            except Exception as e:
                self.logger.error(f"Erro ao finalizar {engine.name}: {str(e)}")

def create_default_multi_engine() -> MultiOCREngine:
    """Cria um engine multi-OCR com as opções disponíveis."""
    multi_engine = MultiOCREngine()
    
    # Adiciona engines disponíveis
    if EASYOCR_AVAILABLE:
        multi_engine.add_engine(EasyOCREngine())
        
    if TESSERACT_AVAILABLE:
        multi_engine.add_engine(TesseractEngine())
        
    if PADDLEOCR_AVAILABLE:
        multi_engine.add_engine(PaddleOCREngine())
        
    return multi_engine 