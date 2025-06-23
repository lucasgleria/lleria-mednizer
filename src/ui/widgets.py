"""
Widgets Personalizados
====================

Este módulo contém widgets personalizados para a interface.
"""

from PyQt5.QtWidgets import (QWidget, QPushButton, QLabel, QLineEdit,
                             QComboBox, QTableWidget, QTableWidgetItem,
                             QProgressBar, QSpinBox, QDoubleSpinBox,
                             QDateEdit, QTextEdit, QScrollArea, QFrame,
                             QVBoxLayout, QHBoxLayout, QGroupBox, QGridLayout)
from PyQt5.QtCore import Qt, pyqtSignal, QDate, QTimer
from PyQt5.QtGui import QPixmap, QImage, QFont

class StyledButton(QPushButton):
    """Botão com estilo personalizado."""
    def __init__(self, text, color="#2196F3", parent=None):
        super().__init__(text, parent)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                color: white;
                border: none;
                border-radius: 4px;
                padding: 4px;
                min-width: 100px;
                min-height: 32px;
            }}
            QPushButton:hover {{
                background-color: {color}dd;
            }}
            QPushButton:pressed {{
                background-color: {color}bb;
            }}
        """)

class StyledLineEdit(QLineEdit):
    """Campo de entrada com estilo personalizado."""
    def __init__(self, placeholder="", parent=None):
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        self.setStyleSheet("""
            QLineEdit {
                border: 1px solid #BDBDBD;
                border-radius: 4px;
                padding: 4px;
                min-width: 200px;
                min-height: 32px;
            }
            QLineEdit:focus {
                border-color: #2196F3;
            }
        """)

class StyledComboBox(QComboBox):
    """ComboBox com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QComboBox {
                border: 1px solid #BDBDBD;
                border-radius: 4px;
                padding: 4px;
                min-width: 200px;
                min-height: 32px;
            }
            QComboBox:focus {
                border-color: #2196F3;
            }
        """)

class StyledTableWidget(QTableWidget):
    """Tabela com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QTableWidget {
                border: 1px solid #BDBDBD;
                border-radius: 4px;
                gridline-color: #BDBDBD;
                background-color: white;
            }
            QTableWidget::item {
                padding: 4px;
            }
            QTableWidget::item:selected {
                background-color: #2196F333;
            }
            QHeaderView::section {
                background-color: #F5F5F5;
                padding: 4px;
                border: none;
                border-right: 1px solid #BDBDBD;
                border-bottom: 1px solid #BDBDBD;
            }
        """)
        self.setAlternatingRowColors(True)
        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.setSelectionMode(QTableWidget.SingleSelection)
        self.setEditTriggers(QTableWidget.NoEditTriggers)
        self.horizontalHeader().setStretchLastSection(True)
        self.verticalHeader().setVisible(False)

class StyledLabel(QLabel):
    """Label com estilo personalizado."""
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setStyleSheet(Styles.get_label_style())

class StyledProgressBar(QProgressBar):
    """Barra de progresso com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(f"""
            QProgressBar {{
                border: 1px solid {Styles.SECONDARY_COLOR};
                border-radius: 4px;
                text-align: center;
                background-color: {Styles.BG_SECONDARY};
            }}
            QProgressBar::chunk {{
                background-color: {Styles.PRIMARY_COLOR};
                border-radius: 3px;
            }}
        """)

class StyledSpinBox(QSpinBox):
    """SpinBox com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(Styles.get_input_style())

class StyledDoubleSpinBox(QDoubleSpinBox):
    """DoubleSpinBox com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(Styles.get_input_style())

class StyledDateEdit(QDateEdit):
    """DateEdit com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(Styles.get_input_style())
        self.setCalendarPopup(True)
        self.setDate(QDate.currentDate())

class StyledTextEdit(QTextEdit):
    """TextEdit com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(Styles.get_input_style())

class ImageLabel(QLabel):
    """Label para exibição de imagens."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAlignment(Qt.AlignCenter)
        self.setMinimumSize(200, 200)
        self.setStyleSheet("""
            QLabel {
                border: 1px solid #BDBDBD;
                border-radius: 4px;
                background-color: #F5F5F5;
            }
        """)

    def set_image(self, image_path):
        """Define a imagem a ser exibida."""
        if image_path:
            pixmap = QPixmap(image_path)
            scaled_pixmap = pixmap.scaled(
                self.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.setPixmap(scaled_pixmap)
        else:
            self.clear()

    def clear(self):
        """Limpa a imagem."""
        super().clear()

class StyledScrollArea(QScrollArea):
    """ScrollArea com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        self.setStyleSheet(f"""
            QScrollArea {{
                border: 1px solid {Styles.SECONDARY_COLOR};
                border-radius: 4px;
                background-color: {Styles.BG_PRIMARY};
            }}
            QScrollBar:vertical {{
                border: none;
                background: {Styles.BG_SECONDARY};
                width: 10px;
                margin: 0px;
            }}
            QScrollBar::handle:vertical {{
                background: {Styles.SECONDARY_COLOR};
                min-height: 20px;
                border-radius: 5px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)

class StyledFrame(QFrame):
    """Frame com estilo personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(f"""
            QFrame {{
                border: 1px solid {Styles.SECONDARY_COLOR};
                border-radius: 4px;
                background-color: {Styles.BG_PRIMARY};
            }}
        """)

class SearchWidget(QWidget):
    """Widget de busca personalizado."""
    search_triggered = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Configura a interface do widget."""
        layout = QHBoxLayout()
        self.setLayout(layout)
        
        self.search_input = StyledLineEdit("Buscar...")
        self.search_button = StyledButton("Buscar")
        
        layout.addWidget(self.search_input)
        layout.addWidget(self.search_button)
        
        self.search_button.clicked.connect(self._on_search)
        self.search_input.returnPressed.connect(self._on_search)

    def _on_search(self):
        """Emite o sinal de busca com o texto atual."""
        text = self.search_input.text().strip()
        if text:
            self.search_triggered.emit(text)

class StatusWidget(QWidget):
    """Widget de status personalizado."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Configura a interface do widget."""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        self.status_label = StyledLabel()
        self.progress_bar = StyledProgressBar()
        self.progress_bar.hide()
        
        layout.addWidget(self.status_label)
        layout.addWidget(self.progress_bar)

    def set_status(self, text, show_progress=False):
        """Define o texto de status e visibilidade da barra de progresso."""
        self.status_label.setText(text)
        self.progress_bar.setVisible(show_progress)

    def set_progress(self, value):
        """Define o valor da barra de progresso."""
        self.progress_bar.setValue(value)
        
    def set_error(self, text):
        """Define um erro no status."""
        self.status_label.setText(f"Erro: {text}")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")

class ArduinoMonitorWidget(QWidget):
    """Widget para monitoramento do Arduino."""
    
    def __init__(self, parent=None):
        """Inicializa o widget."""
        super().__init__(parent)
        self.setup_ui()
        self.setup_timer()
        
    def setup_ui(self):
        """Configura a interface do widget."""
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Grupo de Temperatura e Umidade
        temp_hum_group = QGroupBox("Temperatura e Umidade")
        temp_hum_layout = QGridLayout()
        
        self.temp_label = QLabel("Temperatura: --°C")
        self.hum_label = QLabel("Umidade: --%")
        
        temp_hum_layout.addWidget(self.temp_label, 0, 0)
        temp_hum_layout.addWidget(self.hum_label, 0, 1)
        temp_hum_group.setLayout(temp_hum_layout)
        
        # Grupo de Posição
        position_group = QGroupBox("Posição (mm)")
        position_layout = QGridLayout()
        
        self.pos_x_label = QLabel("X: 0.00")
        self.pos_y_label = QLabel("Y: 0.00")
        self.pos_z_label = QLabel("Z: 0.00")
        
        position_layout.addWidget(self.pos_x_label, 0, 0)
        position_layout.addWidget(self.pos_y_label, 0, 1)
        position_layout.addWidget(self.pos_z_label, 0, 2)
        position_group.setLayout(position_layout)
        
        # Status de Conexão
        self.status_label = QLabel("Status: Desconectado")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")
        
        # Adiciona todos os grupos ao layout principal
        layout.addWidget(temp_hum_group)
        layout.addWidget(position_group)
        layout.addWidget(self.status_label)
        layout.addStretch()
        
        self.setLayout(layout)
        
    def setup_timer(self):
        """Configura o timer para atualização."""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_display)
        self.update_timer.start(1000)  # Atualiza a cada 1 segundo
        
    def update_display(self):
        """Atualiza a exibição dos dados."""
        pass
        
    def update_temperature_humidity(self, temperature: float, humidity: float):
        """Atualiza dados de temperatura e umidade."""
        if temperature is not None:
            self.temp_label.setText(f"Temperatura: {temperature:.1f}°C")
        if humidity is not None:
            self.hum_label.setText(f"Umidade: {humidity:.1f}%")
            
    def update_position(self, x: float, y: float, z: float):
        """Atualiza dados de posição."""
        self.pos_x_label.setText(f"X: {x:.2f}")
        self.pos_y_label.setText(f"Y: {y:.2f}")
        self.pos_z_label.setText(f"Z: {z:.2f}")
        
    def set_connection_status(self, connected: bool):
        """Define o status de conexão."""
        if connected:
            self.status_label.setText("Status: Conectado")
            self.status_label.setStyleSheet("color: green; font-weight: bold;")
        else:
            self.status_label.setText("Status: Desconectado")
            self.status_label.setStyleSheet("color: red; font-weight: bold;")

class ArduinoControlWidget(QWidget):
    """Widget para controle do Arduino."""
    
    # Sinais para comandos
    calibrate_signal = pyqtSignal()
    cancel_signal = pyqtSignal()
    move_signal = pyqtSignal(float, float, float)
    set_speed_signal = pyqtSignal(float)
    
    def __init__(self, parent=None):
        """Inicializa o widget."""
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        """Configura a interface do widget."""
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Grupo de Controles Básicos
        basic_group = QGroupBox("Controles Básicos")
        basic_layout = QHBoxLayout()
        
        self.calibrate_btn = QPushButton("Calibrar")
        self.calibrate_btn.clicked.connect(self.calibrate_signal.emit)
        self.calibrate_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        
        self.cancel_btn = QPushButton("Cancelar")
        self.cancel_btn.clicked.connect(self.cancel_signal.emit)
        self.cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
        """)
        
        basic_layout.addWidget(self.calibrate_btn)
        basic_layout.addWidget(self.cancel_btn)
        basic_group.setLayout(basic_layout)
        
        layout.addWidget(basic_group)
        layout.addStretch()
        
        self.setLayout(layout)
        
    def enable_controls(self, enabled: bool):
        """Habilita ou desabilita os controles."""
        self.calibrate_btn.setEnabled(enabled)
        self.cancel_btn.setEnabled(enabled) 