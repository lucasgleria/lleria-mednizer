"""
Variáveis de Ambiente
===================

Este módulo contém as variáveis de ambiente do sistema.
"""

import os
from pathlib import Path

# Diretório base
BASE_DIR = Path(__file__).parent.parent.parent

# Variáveis de ambiente
ENV = {
    # Ambiente
    "DEBUG": os.getenv("MEDNIZER_DEBUG", "False").lower() == "true",
    "TEST": os.getenv("MEDNIZER_TEST", "False").lower() == "true",
    "DEVELOPMENT": os.getenv("MEDNIZER_DEVELOPMENT", "False").lower() == "true",
    
    # Configurações
    "CONFIG_DIR": os.getenv("MEDNIZER_CONFIG_DIR", str(Path.home() / ".mednizer" / "config")),
    "LOG_DIR": os.getenv("MEDNIZER_LOG_DIR", str(Path.home() / ".mednizer" / "logs")),
    "EXPORT_DIR": os.getenv("MEDNIZER_EXPORT_DIR", str(Path.home() / ".mednizer" / "exports")),
    "TEMP_DIR": os.getenv("MEDNIZER_TEMP_DIR", str(Path.home() / ".mednizer" / "temp")),
    "DATABASE_DIR": os.getenv("MEDNIZER_DATABASE_DIR", str(Path.home() / ".mednizer" / "database")),
    
    # Recursos
    "RESOURCE_DIR": os.getenv("MEDNIZER_RESOURCE_DIR", str(BASE_DIR / "resources")),
    "IMAGE_DIR": os.getenv("MEDNIZER_IMAGE_DIR", str(BASE_DIR / "resources" / "images")),
    "ICON_DIR": os.getenv("MEDNIZER_ICON_DIR", str(BASE_DIR / "resources" / "icons")),
    "STYLE_DIR": os.getenv("MEDNIZER_STYLE_DIR", str(BASE_DIR / "resources" / "styles")),
    
    # Testes
    "TEST_DIR": os.getenv("MEDNIZER_TEST_DIR", str(BASE_DIR / "tests")),
    "TEST_DATA_DIR": os.getenv("MEDNIZER_TEST_DATA_DIR", str(BASE_DIR / "tests" / "data")),
    "TEST_RESULT_DIR": os.getenv("MEDNIZER_TEST_RESULT_DIR", str(BASE_DIR / "tests" / "results")),
    
    # Log
    "LOG_LEVEL": os.getenv("MEDNIZER_LOG_LEVEL", "DEBUG"),
    "LOG_FORMAT": os.getenv("MEDNIZER_LOG_FORMAT", "%(asctime)s - %(levelname)s - %(message)s"),
    "LOG_DATE_FORMAT": os.getenv("MEDNIZER_LOG_DATE_FORMAT", "%Y-%m-%d %H:%M:%S"),
    "LOG_MAX_SIZE": int(os.getenv("MEDNIZER_LOG_MAX_SIZE", "10485760")),  # 10MB
    "LOG_BACKUP_COUNT": int(os.getenv("MEDNIZER_LOG_BACKUP_COUNT", "5")),
    
    # Banco de dados
    "DATABASE_NAME": os.getenv("MEDNIZER_DATABASE_NAME", "mednizer.db"),
    "DATABASE_PATH": os.getenv("MEDNIZER_DATABASE_PATH", str(Path.home() / ".mednizer" / "database" / "mednizer.db")),
    
    # OCR
    "OCR_LANGUAGE": os.getenv("MEDNIZER_OCR_LANGUAGE", "pt"),
    "OCR_CONFIDENCE": float(os.getenv("MEDNIZER_OCR_CONFIDENCE", "0.8")),
    
    # Serial
    "SERIAL_PORT": os.getenv("MEDNIZER_SERIAL_PORT", ""),
    "SERIAL_BAUD_RATE": int(os.getenv("MEDNIZER_SERIAL_BAUD_RATE", "9600")),
    "SERIAL_TIMEOUT": float(os.getenv("MEDNIZER_SERIAL_TIMEOUT", "1.0")),
    "SERIAL_READ_TIMEOUT": float(os.getenv("MEDNIZER_SERIAL_READ_TIMEOUT", "5.0")),
    
    # Exportação
    "EXPORT_FORMAT": os.getenv("MEDNIZER_EXPORT_FORMAT", "CSV"),
    "EXPORT_ENCODING": os.getenv("MEDNIZER_EXPORT_ENCODING", "utf-8"),
    
    # Interface
    "UI_THEME": os.getenv("MEDNIZER_UI_THEME", "light"),
    "UI_LANGUAGE": os.getenv("MEDNIZER_UI_LANGUAGE", "pt"),
    "UI_FONT_SIZE": int(os.getenv("MEDNIZER_UI_FONT_SIZE", "12")),
    "UI_WINDOW_WIDTH": int(os.getenv("MEDNIZER_UI_WINDOW_WIDTH", "800")),
    "UI_WINDOW_HEIGHT": int(os.getenv("MEDNIZER_UI_WINDOW_HEIGHT", "600"))
}

# Funções auxiliares
def is_debug():
    """Retorna se o modo debug está ativo."""
    return ENV["DEBUG"]

def is_test():
    """Retorna se o modo teste está ativo."""
    return ENV["TEST"]

def is_development():
    """Retorna se o modo desenvolvimento está ativo."""
    return ENV["DEVELOPMENT"]

def get_env(key, default=None):
    """Retorna o valor de uma variável de ambiente."""
    return ENV.get(key, default)

def set_env(key, value):
    """Define o valor de uma variável de ambiente."""
    ENV[key] = value
    os.environ[f"MEDNIZER_{key}"] = str(value) 