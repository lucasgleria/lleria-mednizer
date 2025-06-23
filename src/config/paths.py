"""
Caminhos do Sistema
================

Este módulo contém as funções para manipulação de caminhos do sistema.
"""

import os
from pathlib import Path
from typing import Optional

# Diretórios base
BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = BASE_DIR / "data"
CONFIG_DIR = DATA_DIR / "config"
LOG_DIR = DATA_DIR / "logs"
EXPORT_DIR = DATA_DIR / "exports"
TEMP_DIR = DATA_DIR / "temp"
DB_DIR = DATA_DIR / "db"

# Arquivos
CONFIG_FILE = CONFIG_DIR / "config.json"
DB_FILE = DB_DIR / "database.db"

# Recursos
RESOURCE_DIR = BASE_DIR / "resources"
IMAGE_DIR = RESOURCE_DIR / "images"
ICON_DIR = RESOURCE_DIR / "icons"
STYLE_DIR = RESOURCE_DIR / "styles"

# Testes
TEST_DIR = BASE_DIR / "tests"
TEST_DATA_DIR = TEST_DIR / "data"
TEST_RESULTS_DIR = TEST_DIR / "results"

# Tesseract
TESSERACT_DIR = Path("C:/Program Files/Tesseract-OCR")
TESSERACT_EXE = TESSERACT_DIR / "tesseract.exe"

def ensure_directories() -> None:
    """Garante que todos os diretórios necessários existem."""
    directories = [
        DATA_DIR,
        CONFIG_DIR,
        LOG_DIR,
        EXPORT_DIR,
        TEMP_DIR,
        DB_DIR,
        RESOURCE_DIR,
        IMAGE_DIR,
        ICON_DIR,
        STYLE_DIR,
        TEST_DIR,
        TEST_DATA_DIR,
        TEST_RESULTS_DIR
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

def get_database_path() -> Path:
    """Retorna o caminho do banco de dados."""
    return DB_FILE

def get_config_path() -> Path:
    """Retorna o caminho do arquivo de configuração."""
    return CONFIG_FILE

def get_log_path() -> Path:
    """Retorna o caminho do diretório de logs."""
    return LOG_DIR

def get_export_path() -> Path:
    """Retorna o caminho do diretório de exportação."""
    return EXPORT_DIR

def get_temp_path() -> Path:
    """Retorna o caminho do diretório temporário."""
    return TEMP_DIR

def get_resource_path() -> Path:
    """Retorna o caminho do diretório de recursos."""
    return RESOURCE_DIR

def get_image_path() -> Path:
    """Retorna o caminho do diretório de imagens."""
    return IMAGE_DIR

def get_icon_path() -> Path:
    """Retorna o caminho do diretório de ícones."""
    return ICON_DIR

def get_style_path() -> Path:
    """Retorna o caminho do diretório de estilos."""
    return STYLE_DIR

def get_test_path() -> Path:
    """Retorna o caminho do diretório de testes."""
    return TEST_DIR

def get_test_data_path() -> Path:
    """Retorna o caminho do diretório de dados de teste."""
    return TEST_DATA_DIR

def get_test_results_path() -> Path:
    """Retorna o caminho do diretório de resultados de teste."""
    return TEST_RESULTS_DIR

def get_tesseract_path() -> Optional[str]:
    """Retorna o caminho do executável do Tesseract.
    
    Returns:
        Optional[str]: Caminho do executável do Tesseract ou None se não encontrado.
    """
    # Verifica se o Tesseract está instalado no caminho padrão
    if TESSERACT_EXE.exists():
        return str(TESSERACT_EXE)
        
    # Verifica se o Tesseract está no PATH
    tesseract_path = os.environ.get("TESSERACT_PATH")
    if tesseract_path and os.path.exists(tesseract_path):
        return tesseract_path
        
    return None

# Garante que os diretórios existam ao importar o módulo
ensure_directories() 