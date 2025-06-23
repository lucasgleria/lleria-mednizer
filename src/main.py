"""
Arquivo Principal
==============

Este módulo contém a função principal que inicia o sistema.
"""

import sys
import os
from pathlib import Path

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt

from src.config.paths import ensure_directories
from src.config.settings import load_settings
from src.database import run_migrations
from src.ui import MainWindow, ConfigWindow, PreviewWindow, LogWindow, Styles, Widgets
from src.services.config_service import ConfigService
from src.services.log_service import LogService
from src.services.ocr_service import OCRService
from src.services.serial_service import SerialService
from src.services.export_service import ExportService

def main():
    """Função principal que inicia o sistema."""
    try:
        # Inicializa o Qt
        app = QApplication(sys.argv)
        app.setStyle("Fusion")
        
        # Garante que os diretórios existem
        ensure_directories()
        
        # Carrega as configurações
        settings = load_settings()
        
        # Executa as migrações do banco
        if not run_migrations():
            raise Exception("Erro ao executar migrações do banco de dados")
            
        # Inicializa os serviços
        config_service = ConfigService()
        log_service = LogService()
        
        # Inicializa o serviço OCR (a inicialização será feita sob demanda)
        ocr_service = OCRService()
            
        serial_service = SerialService()
        export_service = ExportService()
        
        # Conecta o sinal de aboutToQuit para finalizar o serviço OCR
        app.aboutToQuit.connect(ocr_service.finalize)
        
        # Inicializa a janela principal
        window = MainWindow(
            serial_service=serial_service,
            ocr_service=ocr_service,
            export_service=export_service
        )
        
        # Exibe a janela
        window.show()
        
        # Executa o loop principal
        return app.exec_()
        
    except Exception as e:
        print(f"Erro ao iniciar o sistema: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main()) 