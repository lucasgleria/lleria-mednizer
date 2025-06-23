"""
Widget de Controle Arduino
=========================

Este módulo contém o widget para controle de comandos do Arduino.
"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QGroupBox, QGridLayout, QLabel, QSpinBox, QDoubleSpinBox
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont
import logging

logger = logging.getLogger(__name__)

class ArduinoControlWidget(QWidget):
    """Widget para controle do Arduino."""
    
    # Sinais para comandos
    calibrate_signal = pyqtSignal()
    cancel_signal = pyqtSignal()
    move_signal = pyqtSignal(float, float, float)
    set_speed_signal = pyqtSignal(float)
    guardar_produto_signal = pyqtSignal(float, float)
    retirar_produto_signal = pyqtSignal(float, float)
    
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
        self.calibrate_btn.clicked.connect(lambda: self.calibrate_signal.emit())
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
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        
        self.cancel_btn = QPushButton("Cancelar")
        self.cancel_btn.clicked.connect(lambda: self.cancel_signal.emit())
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
            QPushButton:pressed {
                background-color: #c62828;
            }
        """)
        
        basic_layout.addWidget(self.calibrate_btn)
        basic_layout.addWidget(self.cancel_btn)
        basic_group.setLayout(basic_layout)
        
        # Grupo de Movimento
        movement_group = QGroupBox("Movimento")
        movement_layout = QGridLayout()
        
        # Controles de posição
        movement_layout.addWidget(QLabel("Posição X:"), 0, 0)
        self.pos_x_spin = QDoubleSpinBox()
        self.pos_x_spin.setRange(-1000, 1000)
        self.pos_x_spin.setDecimals(2)
        self.pos_x_spin.setSuffix(" mm")
        movement_layout.addWidget(self.pos_x_spin, 0, 1)
        
        movement_layout.addWidget(QLabel("Posição Y:"), 1, 0)
        self.pos_y_spin = QDoubleSpinBox()
        self.pos_y_spin.setRange(-1000, 1000)
        self.pos_y_spin.setDecimals(2)
        self.pos_y_spin.setSuffix(" mm")
        movement_layout.addWidget(self.pos_y_spin, 1, 1)
        
        movement_layout.addWidget(QLabel("Posição Z:"), 2, 0)
        self.pos_z_spin = QDoubleSpinBox()
        self.pos_z_spin.setRange(-1000, 1000)
        self.pos_z_spin.setDecimals(2)
        self.pos_z_spin.setSuffix(" mm")
        movement_layout.addWidget(self.pos_z_spin, 2, 1)
        
        # Botão de movimento
        self.move_btn = QPushButton("Mover")
        self.move_btn.clicked.connect(self.on_move_clicked)
        self.move_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
        """)
        movement_layout.addWidget(self.move_btn, 3, 0, 1, 2)
        
        movement_group.setLayout(movement_layout)
        
        # Grupo de Velocidade
        speed_group = QGroupBox("Velocidade")
        speed_layout = QHBoxLayout()
        
        speed_layout.addWidget(QLabel("Velocidade:"))
        self.speed_spin = QSpinBox()
        self.speed_spin.setRange(1, 10000)
        self.speed_spin.setSuffix(" mm/min")
        self.speed_spin.setValue(1000)
        speed_layout.addWidget(self.speed_spin)
        
        self.set_speed_btn = QPushButton("Definir")
        self.set_speed_btn.clicked.connect(self.on_set_speed_clicked)
        self.set_speed_btn.setStyleSheet("""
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
            QPushButton:pressed {
                background-color: #E65100;
            }
        """)
        speed_layout.addWidget(self.set_speed_btn)
        
        speed_group.setLayout(speed_layout)
        
        # Grupo de Controle de Produtos
        products_group = QGroupBox("Controle de Produtos")
        products_layout = QGridLayout()
        
        # Controles de posição do produto
        products_layout.addWidget(QLabel("Posição X:"), 0, 0)
        self.prod_x_spin = QDoubleSpinBox()
        self.prod_x_spin.setRange(-1000, 1000)
        self.prod_x_spin.setDecimals(2)
        self.prod_x_spin.setSuffix(" mm")
        products_layout.addWidget(self.prod_x_spin, 0, 1)
        
        products_layout.addWidget(QLabel("Posição Z:"), 1, 0)
        self.prod_z_spin = QDoubleSpinBox()
        self.prod_z_spin.setRange(-1000, 1000)
        self.prod_z_spin.setDecimals(2)
        self.prod_z_spin.setSuffix(" mm")
        products_layout.addWidget(self.prod_z_spin, 1, 1)
        
        # Botões de ação
        self.guardar_btn = QPushButton("Guardar Produto")
        self.guardar_btn.clicked.connect(self.on_guardar_clicked)
        self.guardar_btn.setStyleSheet("""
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
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        products_layout.addWidget(self.guardar_btn, 2, 0)
        
        self.retirar_btn = QPushButton("Retirar Produto")
        self.retirar_btn.clicked.connect(self.on_retirar_clicked)
        self.retirar_btn.setStyleSheet("""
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
            QPushButton:pressed {
                background-color: #E65100;
            }
        """)
        products_layout.addWidget(self.retirar_btn, 2, 1)
        
        products_group.setLayout(products_layout)
        
        # Adiciona todos os grupos ao layout principal
        layout.addWidget(basic_group)
        layout.addWidget(movement_group)
        layout.addWidget(speed_group)
        layout.addWidget(products_group)
        layout.addStretch()
        
        self.setLayout(layout)
        self.apply_styles()
        
    def apply_styles(self):
        """Aplica estilos ao widget."""
        self.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #BDBDBD;
                border-radius: 5px;
                margin-top: 1ex;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QLabel {
                font-size: 12px;
                padding: 5px;
            }
            QSpinBox, QDoubleSpinBox {
                padding: 5px;
                border: 1px solid #BDBDBD;
                border-radius: 3px;
                background-color: white;
            }
        """)
        
    def on_move_clicked(self):
        """Handler para o botão de movimento."""
        x = self.pos_x_spin.value()
        y = self.pos_y_spin.value()
        z = self.pos_z_spin.value()
        self.move_signal.emit(x, y, z)
        
    def on_set_speed_clicked(self):
        """Handler para o botão de definir velocidade."""
        speed = self.speed_spin.value()
        self.set_speed_signal.emit(speed)
    
    def on_guardar_clicked(self):
        """Handler para o botão de guardar produto."""
        x = self.prod_x_spin.value()
        z = self.prod_z_spin.value()
        self.guardar_produto_signal.emit(x, z)
    
    def on_retirar_clicked(self):
        """Handler para o botão de retirar produto."""
        x = self.prod_x_spin.value()
        z = self.prod_z_spin.value()
        self.retirar_produto_signal.emit(x, z)
        
    def set_position(self, x: float, y: float, z: float):
        """Define a posição atual nos controles."""
        self.pos_x_spin.setValue(x)
        self.pos_y_spin.setValue(y)
        self.pos_z_spin.setValue(z)
        
    def set_speed(self, speed: float):
        """Define a velocidade atual no controle."""
        self.speed_spin.setValue(speed)
    
    def set_product_position(self, x: float, z: float):
        """Define a posição do produto nos controles."""
        self.prod_x_spin.setValue(x)
        self.prod_z_spin.setValue(z)
        
    def enable_controls(self, enabled: bool):
        """Habilita ou desabilita os controles."""
        # Garante que 'enabled' seja sempre um booleano
        enabled_bool = bool(enabled)
        
        try:
            # Verifica se todos os widgets foram inicializados
            widgets_to_check = [
                'calibrate_btn', 'cancel_btn', 'move_btn', 'set_speed_btn',
                'pos_x_spin', 'pos_y_spin', 'pos_z_spin', 'speed_spin',
                'prod_x_spin', 'prod_z_spin', 'guardar_btn', 'retirar_btn'
            ]
            
            for widget_name in widgets_to_check:
                if hasattr(self, widget_name):
                    widget = getattr(self, widget_name)
                    if widget is not None:
                        widget.setEnabled(enabled_bool)
                    else:
                        logger.warning(f"Widget {widget_name} é None")
                else:
                    logger.warning(f"Widget {widget_name} não foi encontrado")
                    
        except Exception as e:
            logger.error(f"Erro ao habilitar/desabilitar controles: {e}") 