"""
Módulo de Banco de Dados
=====================

Este módulo contém as classes e funções para manipulação do banco de dados.
"""

from .database import Database
from .sqlite_database import SQLiteDatabase
from .models import Config, Document, Extraction, Log
from .migrations import run_migrations

__all__ = [
    "Database",
    "SQLiteDatabase",
    "Config",
    "Document",
    "Extraction",
    "Log",
    "run_migrations"
] 