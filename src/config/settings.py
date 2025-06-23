"""
Configurações do Sistema
=======================

Este módulo contém as configurações gerais do sistema.
"""

import os
import json
from pathlib import Path
from typing import Dict, Any, Optional

from .paths import get_config_path, ensure_directories, get_database_path
from .constants import DEFAULT_CONFIG

def load_settings() -> Dict[str, Any]:
    """Carrega as configurações do sistema."""
    try:
        # Garante que o diretório existe
        ensure_directories()
        
        # Obtém o caminho do arquivo de configuração
        config_path = get_config_path()
        
        # Se o arquivo não existe, cria com as configurações padrão
        if not config_path.exists():
            save_settings(DEFAULT_CONFIG)
            return DEFAULT_CONFIG
            
        # Carrega as configurações do arquivo
        with open(config_path, "r", encoding="utf-8") as f:
            settings = json.load(f)
            
        # Atualiza com as configurações padrão
        for key, value in DEFAULT_CONFIG.items():
            if key not in settings:
                settings[key] = value
                
        return settings
        
    except Exception as e:
        print(f"Erro ao carregar configurações: {str(e)}")
        return DEFAULT_CONFIG

def save_settings(settings: Dict[str, Any]) -> bool:
    """Salva as configurações do sistema."""
    try:
        # Garante que o diretório existe
        ensure_directories()
        
        # Obtém o caminho do arquivo de configuração
        config_path = get_config_path()
        
        # Salva as configurações no arquivo
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2, ensure_ascii=False)
            
        return True
        
    except Exception as e:
        print(f"Erro ao salvar configurações: {str(e)}")
        return False

def get_setting(key: str, default: Any = None) -> Any:
    """Obtém o valor de uma configuração."""
    try:
        settings = load_settings()
        return settings.get(key, default)
        
    except Exception as e:
        print(f"Erro ao obter configuração: {str(e)}")
        return default

def set_setting(key: str, value: Any) -> bool:
    """Define o valor de uma configuração."""
    try:
        settings = load_settings()
        settings[key] = value
        return save_settings(settings)
        
    except Exception as e:
        print(f"Erro ao definir configuração: {str(e)}")
        return False

def reset_settings() -> bool:
    """Reseta as configurações para os valores padrão."""
    try:
        return save_settings(DEFAULT_CONFIG)
        
    except Exception as e:
        print(f"Erro ao resetar configurações: {str(e)}")
        return False

# Diretórios
BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = BASE_DIR / 'data'
CONFIG_DIR = DATA_DIR / "config"
LOG_DIR = DATA_DIR / "logs"
EXPORT_DIR = DATA_DIR / "exports"
TEMP_DIR = DATA_DIR / "temp"
IMAGES_DIR = DATA_DIR / 'images'
PDFS_DIR = DATA_DIR / 'pdfs'

# Cria diretórios se não existirem
for directory in [DATA_DIR, CONFIG_DIR, LOG_DIR, EXPORT_DIR, TEMP_DIR, IMAGES_DIR, PDFS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Configurações do banco de dados
DATABASE = get_database_path()
DATABASE_NAME = 'database.db'

# Configurações do OCR
OCR = {
    "languages": ["pt", "en"],
    "default_language": "pt",
    "confidence_threshold": 80,
    "timeout": 5,
    "confidence_threshold_value": 0.7
}

# Configurações de serial
SERIAL = {
    "baud_rates": [9600, 19200, 38400, 57600, 115200],
    "default_baud_rate": 9600,
    "timeout": 5,
    "read_timeout": 1,
    "write_timeout": 1,
    "buffer_size": 1024
}

# Configurações de exportação
EXPORT = {
    "formats": ["CSV", "Excel", "JSON"],
    "default_format": "CSV",
    "encoding": "utf-8"
}

# Configurações da interface
UI = {
    "window": {
        "title": "Mednizer",
        "min_width": 800,
        "min_height": 600,
        "size": (1024, 768)
    },
    "table": {
        "page_size": 50,
        "max_rows": 1000
    },
    "preview": {
        "max_width": 800,
        "max_height": 600
    },
    "font": "Arial",
    "font_size": 12,
    "theme": "lightblue7"
}

# Configurações de log
LOG = {
    "level": "DEBUG",
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "date_format": "%Y-%m-%d %H:%M:%S",
    "max_size": 10 * 1024 * 1024,  # 10MB
    "backup_count": 5
}

# Configurações de ambiente
ENV = {
    "debug": os.getenv("MEDNIZER_DEBUG", "False").lower() == "true",
    "test": os.getenv("MEDNIZER_TEST", "False").lower() == "true"
}

# Configurações de Monitoramento
TEMPERATURE_THRESHOLD = 30  # °C
HUMIDITY_THRESHOLD = 70  # %
UPDATE_INTERVAL = 60  # segundos

# Configurações de PDF
PDF_ZOOM_FACTOR = 1.5
PDF_MAX_PAGES = 100

# Configurações de imagem
IMAGE_MAX_SIZE = (800, 600)
IMAGE_FORMATS = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']

# Configurações de logging
LOG_FILE = BASE_DIR / 'mednizer.log'
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
LOG_LEVEL = 'INFO'

# Configurações de PDF
PDF_MAX_SIZE = (800, 600)
PDF_DPI = 200

# Configurações de OCR
OCR_LANGUAGES = ['pt', 'en']

# Configurações de banco de dados
DATABASE_PATH = 'database/mednizer.db'

# Configurações de serial
DEFAULT_SERIAL_PORT = 'COM3'
DEFAULT_BAUD_RATE = 9600
DEFAULT_UPDATE_INTERVAL = 5  # segundos

# Configurações de estilo
STYLE_SHEET = """
QMainWindow {
    background-color: #f0f0f0;
}

QPushButton {
    background-color: #2196F3;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
}

QPushButton:hover {
    background-color: #1976D2;
}

QPushButton:disabled {
    background-color: #BDBDBD;
}

QLineEdit {
    padding: 8px;
    border: 1px solid #BDBDBD;
    border-radius: 4px;
}

QLineEdit:focus {
    border: 1px solid #2196F3;
}

QTableWidget {
    border: 1px solid #BDBDBD;
    border-radius: 4px;
    gridline-color: #E0E0E0;
}

QTableWidget::item {
    padding: 8px;
}

QTableWidget::item:selected {
    background-color: #E3F2FD;
    color: black;
}

QHeaderView::section {
    background-color: #F5F5F5;
    padding: 8px;
    border: none;
    border-right: 1px solid #E0E0E0;
    border-bottom: 1px solid #E0E0E0;
}

QGroupBox {
    border: 1px solid #BDBDBD;
    border-radius: 4px;
    margin-top: 16px;
    padding-top: 16px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 8px;
}

QSpinBox, QDoubleSpinBox, QComboBox {
    padding: 8px;
    border: 1px solid #BDBDBD;
    border-radius: 4px;
}

QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {
    border: 1px solid #2196F3;
}

QComboBox::drop-down {
    border: none;
}

QComboBox::down-arrow {
    image: url(resources/down-arrow.png);
    width: 12px;
    height: 12px;
}

QMessageBox {
    background-color: white;
}

QMessageBox QPushButton {
    min-width: 80px;
}
"""

# Configurações de PDF
PDF_MAX_SIZE = (800, 600)
PDF_DPI = 200

# Configurações de OCR
OCR_LANGUAGES = ['pt', 'en']

# Configurações de banco de dados
DATABASE_PATH = 'database/mednizer.db'

# Configurações de serial
DEFAULT_SERIAL_PORT = 'COM3'
DEFAULT_BAUD_RATE = 9600
DEFAULT_UPDATE_INTERVAL = 5  # segundos

# Criar diretórios se não existirem
for directory in [IMAGES_DIR, PDFS_DIR]:
    directory.mkdir(parents=True, exist_ok=True) 