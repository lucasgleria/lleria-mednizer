"""
Serviços
========

Este módulo contém todos os serviços da aplicação.
"""

from .config_service import ConfigService
from .log_service import LogService
from .ocr_service import OCRService
from .ocr_processors import OCRProcessor
from .ocr_engines import (
    OCREngine, EasyOCREngine, TesseractEngine, PaddleOCREngine,
    MultiOCREngine, create_default_multi_engine
)
from .ocr_extractors import (
    extract_nome, extract_quantidade_and_medida, extract_registry_number,
    extract_expiration_date, extract_fabricante, extract_concentracao,
    extract_apresentacao, extract_all_medicine_info, validate_nome_ocr
)
from .pdf_service import PDFService
from .serial_service import SerialService
from .image_service import ImageService
from .extraction_service import ExtractionService

__all__ = [
    'ConfigService',
    'LogService',
    'OCRService',
    'OCRProcessor',
    'OCREngine',
    'EasyOCREngine',
    'TesseractEngine', 
    'PaddleOCREngine',
    'MultiOCREngine',
    'create_default_multi_engine',
    'extract_nome',
    'extract_quantidade_and_medida',
    'extract_registry_number',
    'extract_expiration_date',
    'extract_fabricante',
    'extract_concentracao',
    'extract_apresentacao',
    'extract_all_medicine_info',
    'validate_nome_ocr',
    'PDFService',
    'SerialService',
    'ImageService',
    'ExtractionService'
] 