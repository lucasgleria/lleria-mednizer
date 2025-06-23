"""
Sistema de Extração de Dados
==========================

Este módulo contém o sistema de extração de dados.
"""

from .config import settings, constants, paths, environment
from .database import Database, SQLiteDatabase, Config, Document, Extraction, Log, run_migrations
from .services import ConfigService, LogService, SerialService, OCRService, PDFService, ImageService, ExtractionService
from .ui import MainWindow, ConfigWindow, PreviewWindow, LogWindow, Widgets, Styles

__version__ = "1.0.0"
__author__ = "Lucas"

__all__ = [
    "settings",
    "constants",
    "paths",
    "environment",
    "Database",
    "SQLiteDatabase",
    "Config",
    "Document",
    "Extraction",
    "Log",
    "run_migrations",
    "ConfigService",
    "LogService",
    "SerialService",
    "OCRService",
    "PDFService",
    "ImageService",
    "ExtractionService",
    "MainWindow",
    "ConfigWindow",
    "PreviewWindow",
    "LogWindow",
    "Widgets",
    "Styles"
] 