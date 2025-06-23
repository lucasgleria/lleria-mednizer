"""
Modelos do Banco de Dados
======================

Este módulo contém as classes que representam as entidades do banco de dados.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional, Dict, Any

@dataclass
class Config:
    """Configuração do sistema."""
    id: Optional[int] = None
    key: str = ""
    value: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

@dataclass
class Document:
    """Documento processado."""
    id: Optional[int] = None
    filename: str = ""
    filepath: str = ""
    filetype: str = ""
    filesize: int = 0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    status: str = "pending"
    error: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

@dataclass
class Extraction:
    """Extração de texto de um documento."""
    id: Optional[int] = None
    document_id: int = 0
    field_name: str = ""
    field_value: Optional[str] = None
    confidence: Optional[float] = None
    created_at: Optional[datetime] = None

@dataclass
class Log:
    """Log do sistema."""
    id: Optional[int] = None
    level: str = ""
    message: str = ""
    created_at: Optional[datetime] = None 