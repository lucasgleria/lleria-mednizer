"""
Janela de Configurações
=====================

Este módulo contém a janela de configurações do sistema.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QComboBox, QPushButton, QGroupBox, QGridLayout, QMessageBox, QCheckBox, QSpinBox
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

from .widgets import StyledButton, StyledFrame
from .styles import Styles
from src.services.serial_service import SerialService
from src.config.constants import BAUD_RATES

class ConfigWindow(QMainWindow):
    """Janela de configurações do sistema."""
    
    # Sinais
    config_saved = pyqtSignal()
    
    def __init__(self, serial_service: SerialService, parent=None):
        """Inicializa a janela de configurações."""
        super().__init__(parent)
        self.serial_service = serial_service
        self.setup_ui()
        self.load_current_config()
        
    def setup_ui(self):
        """Configura a interface da janela."""
        self.setWindowTitle("Configurações - Mednizer")
        self.setMinimumSize(500, 400)
        self.setStyleSheet(Styles.get_application_style())
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Grupo de Aparência
        appearance_group = QGroupBox("Aparência")
        appearance_layout = QGridLayout()
        
        appearance_layout.addWidget(QLabel("Tema:"), 0, 0)
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(['Fusion', 'Windows', 'Macintosh', 'Plastique'])
        self.theme_combo.currentTextChanged.connect(self.on_theme_changed)
        appearance_layout.addWidget(self.theme_combo, 0, 1)
        
        appearance_layout.addWidget(QLabel("Tamanho da Fonte:"), 1, 0)
        self.font_size_combo = QComboBox()
        self.font_size_combo.addItems([str(i) for i in range(8, 25)])
        self.font_size_combo.currentTextChanged.connect(self.on_font_size_changed)
        appearance_layout.addWidget(self.font_size_combo, 1, 1)
        
        appearance_group.setLayout(appearance_layout)
        
        # Grupo de Comunicação Serial
        serial_group = QGroupBox("Comunicação Serial")
        serial_layout = QGridLayout()
        
        serial_layout.addWidget(QLabel("Porta COM:"), 0, 0)
        self.port_combo = QComboBox()
        self.refresh_ports()
        serial_layout.addWidget(self.port_combo, 0, 1)
        
        refresh_btn = StyledButton("Atualizar Portas")
        refresh_btn.clicked.connect(self.refresh_ports)
        serial_layout.addWidget(refresh_btn, 0, 2)
        
        serial_layout.addWidget(QLabel("Taxa de Banda:"), 1, 0)
        self.baud_combo = QComboBox()
        self.baud_combo.addItems(BAUD_RATES)
        self.baud_combo.setCurrentText('9600')
        serial_layout.addWidget(self.baud_combo, 1, 1)
        
        serial_group.setLayout(serial_layout)
        
        # Seção OCR
        ocr_group = QGroupBox("Configurações OCR")
        ocr_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #BDBDBD;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        
        ocr_layout = QVBoxLayout()
        
        # Engines disponíveis
        engines_label = QLabel("Engines OCR Disponíveis:")
        engines_label.setStyleSheet("font-weight: bold; color: #1976D2;")
        ocr_layout.addWidget(engines_label)
        
        self.easyocr_checkbox = QCheckBox("EasyOCR (Recomendado)")
        self.easyocr_checkbox.setChecked(True)
        self.easyocr_checkbox.setStyleSheet("""
            QCheckBox {
                padding: 5px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
        """)
        ocr_layout.addWidget(self.easyocr_checkbox)
        
        self.tesseract_checkbox = QCheckBox("Tesseract")
        self.tesseract_checkbox.setStyleSheet("""
            QCheckBox {
                padding: 5px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
        """)
        ocr_layout.addWidget(self.tesseract_checkbox)
        
        self.paddleocr_checkbox = QCheckBox("PaddleOCR")
        self.paddleocr_checkbox.setStyleSheet("""
            QCheckBox {
                padding: 5px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
        """)
        ocr_layout.addWidget(self.paddleocr_checkbox)
        
        # Configurações de timeout
        timeout_layout = QHBoxLayout()
        timeout_label = QLabel("Timeout por engine (segundos):")
        timeout_label.setStyleSheet("font-weight: bold;")
        timeout_layout.addWidget(timeout_label)
        
        self.timeout_spinbox = QSpinBox()
        self.timeout_spinbox.setRange(10, 120)
        self.timeout_spinbox.setValue(30)
        self.timeout_spinbox.setStyleSheet("""
            QSpinBox {
                padding: 5px;
                border: 1px solid #BDBDBD;
                border-radius: 3px;
            }
        """)
        timeout_layout.addWidget(self.timeout_spinbox)
        timeout_layout.addStretch()
        
        ocr_layout.addLayout(timeout_layout)
        
        # Configurações de confiança
        confidence_layout = QHBoxLayout()
        confidence_label = QLabel("Confiança mínima (%):")
        confidence_label.setStyleSheet("font-weight: bold;")
        confidence_layout.addWidget(confidence_label)
        
        self.confidence_spinbox = QSpinBox()
        self.confidence_spinbox.setRange(10, 100)
        self.confidence_spinbox.setValue(50)
        self.confidence_spinbox.setSuffix("%")
        self.confidence_spinbox.setStyleSheet("""
            QSpinBox {
                padding: 5px;
                border: 1px solid #BDBDBD;
                border-radius: 3px;
            }
        """)
        confidence_layout.addWidget(self.confidence_spinbox)
        confidence_layout.addStretch()
        
        ocr_layout.addLayout(confidence_layout)
        
        # Botão para testar engines
        test_engines_btn = QPushButton("🧪 Testar Engines OCR")
        test_engines_btn.clicked.connect(self.test_ocr_engines)
        test_engines_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #F57C00;
            }
        """)
        ocr_layout.addWidget(test_engines_btn)
        
        ocr_group.setLayout(ocr_layout)
        
        # Botões de ação
        button_layout = QHBoxLayout()
        
        self.save_btn = StyledButton("Salvar e Conectar")
        self.save_btn.clicked.connect(self.save_config)
        self.save_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        
        self.cancel_btn = StyledButton("Cancelar")
        self.cancel_btn.clicked.connect(self.close)
        self.cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
            QPushButton:pressed {
                background-color: #c62828;
            }
        """)
        
        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(self.cancel_btn)
        
        # Adiciona todos os grupos ao layout principal
        layout.addWidget(appearance_group)
        layout.addWidget(serial_group)
        layout.addWidget(ocr_group)
        layout.addStretch()
        layout.addLayout(button_layout)
        
        central_widget.setLayout(layout)
        
    def refresh_ports(self):
        """Atualiza a lista de portas disponíveis."""
        self.port_combo.clear()
        ports = self.serial_service.get_available_ports()
        if ports:
            self.port_combo.addItems(ports)
        else:
            self.port_combo.addItem("Nenhuma porta encontrada")
            
    def load_current_config(self):
        """Carrega a configuração atual."""
        try:
            # Carrega configuração atual do serial
            current_port, current_baud = self.serial_service.get_current_port()
            
            if current_port:
                index = self.port_combo.findText(current_port)
                if index >= 0:
                    self.port_combo.setCurrentIndex(index)
                    
            if current_baud:
                index = self.baud_combo.findText(current_baud)
                if index >= 0:
                    self.baud_combo.setCurrentIndex(index)
                    
        except Exception as e:
            print(f"Erro ao carregar configuração: {str(e)}")
            
    def on_theme_changed(self, theme: str):
        """Handler para mudança de tema."""
        # Aqui você pode implementar a mudança de tema
        print(f"Tema alterado para: {theme}")
        
    def on_font_size_changed(self, size: str):
        """Handler para mudança de tamanho da fonte."""
        # Aqui você pode implementar a mudança de tamanho da fonte
        print(f"Tamanho da fonte alterado para: {size}")
        
    def save_config(self):
        """Salva a configuração."""
        try:
            port = self.port_combo.currentText()
            baud_rate = self.baud_combo.currentText()
            
            if not port or port == "Nenhuma porta encontrada":
                QMessageBox.warning(self, "Erro", "Selecione uma porta COM válida!")
                return
                
            if not baud_rate:
                QMessageBox.warning(self, "Erro", "Selecione uma taxa de banda válida!")
                return
                
            # Primeiro, desconecta se já houver uma conexão ativa
            if self.serial_service.is_connected():
                self.serial_service.disconnect()

            # Conecta ao Arduino com as novas configurações
            if self.serial_service.connect(port, int(baud_rate)):
                # Inicia o monitoramento
                if self.serial_service.start_monitoring():
                    QMessageBox.information(self, "Sucesso", 
                                          f"Conectado com sucesso!\nPorta: {port}\nTaxa: {baud_rate}")
                    self.config_saved.emit()
                    self.close()
                else:
                    QMessageBox.warning(self, "Aviso", 
                                      "Conectado, mas não foi possível iniciar o monitoramento.")
            else:
                QMessageBox.critical(self, "Erro", 
                                   "Erro ao conectar ao Arduino!\nVerifique a porta, a taxa de banda e se o dispositivo está conectado.")
                
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao salvar configuração: {str(e)}")
            
    def closeEvent(self, event):
        """Handler para fechamento da janela."""
        # Aqui você pode adicionar lógica adicional antes de fechar
        event.accept()

    def test_ocr_engines(self):
        """Testa os engines OCR disponíveis."""
        try:
            from ..services.ocr_engines import create_default_multi_engine
            from ..services.ocr_processors import OCRProcessor
            
            # Cria um engine multi-OCR para teste
            multi_engine = create_default_multi_engine()
            
            # Inicializa
            if not multi_engine.initialize():
                QMessageBox.warning(self, "Teste OCR", "Nenhum engine OCR pôde ser inicializado.")
                return
            
            # Cria uma imagem de teste simples
            import cv2
            import numpy as np
            
            # Cria uma imagem com texto de teste
            img = np.ones((200, 400, 3), dtype=np.uint8) * 255
            cv2.putText(img, "Teste OCR", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 3)
            cv2.putText(img, "Paracetamol 500mg", (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
            
            # Testa cada engine
            results = {}
            for engine in multi_engine.engines:
                if engine.initialized:
                    try:
                        text = engine.extract_text(img)
                        results[engine.name] = text if text.strip() else "Nenhum texto detectado"
                    except Exception as e:
                        results[engine.name] = f"Erro: {str(e)}"
            
            # Mostra resultados
            if results:
                result_text = "Resultados do teste OCR:\n\n"
                for engine_name, text in results.items():
                    result_text += f"• {engine_name}:\n  {text}\n\n"
                
                QMessageBox.information(self, "Teste OCR", result_text)
            else:
                QMessageBox.warning(self, "Teste OCR", "Nenhum engine retornou resultados.")
                
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao testar engines OCR: {str(e)}")
        finally:
            try:
                multi_engine.finalize()
            except:
                pass 