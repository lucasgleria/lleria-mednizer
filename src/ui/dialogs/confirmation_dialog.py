"""
Diálogos de Confirmação
======================

Este módulo contém diálogos personalizados para confirmações de ações.
"""

from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QTextEdit, QGroupBox, QGridLayout
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap, QIcon

class ProductActionDialog(QDialog):
    """Diálogo para confirmação de ações com produtos."""
    
    # Sinais
    confirmed = pyqtSignal()
    cancelled = pyqtSignal()
    
    def __init__(self, action_type: str, product_info: dict, position: tuple, parent=None):
        """Inicializa o diálogo.
        
        Args:
            action_type: Tipo de ação ('guardar' ou 'retirar')
            product_info: Informações do produto
            position: Tupla com (x, z) da posição
            parent: Widget pai
        """
        super().__init__(parent)
        self.action_type = action_type
        self.product_info = product_info
        self.position = position
        
        self.setup_ui()
        self.setup_connections()
        
    def setup_ui(self):
        """Configura a interface do diálogo."""
        self.setWindowTitle(f"Confirmar {self.action_type.title()}")
        self.setModal(True)
        self.setMinimumSize(500, 400)
        
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        # Título
        title_label = QLabel(f"Confirmar {self.action_type.title()} de Produto")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #1976D2;
                padding: 10px;
            }
        """)
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # Informações do produto
        if self.product_info:
            product_group = QGroupBox("Informações do Produto")
            product_layout = QGridLayout()
            
            # Nome
            product_layout.addWidget(QLabel("Nome:"), 0, 0)
            name_label = QLabel(self.product_info.get('nome', 'N/A'))
            name_label.setStyleSheet("font-weight: bold;")
            product_layout.addWidget(name_label, 0, 1)
            
            # Registro
            product_layout.addWidget(QLabel("Registro:"), 1, 0)
            product_layout.addWidget(QLabel(self.product_info.get('registro', 'N/A')), 1, 1)
            
            # Quantidade
            product_layout.addWidget(QLabel("Quantidade:"), 2, 0)
            quantidade = self.product_info.get('quantidade', 0)
            medida = self.product_info.get('medida', '')
            quantidade_text = f"{quantidade} {medida}" if medida else str(quantidade)
            product_layout.addWidget(QLabel(quantidade_text), 2, 1)
            
            # Validade
            product_layout.addWidget(QLabel("Validade:"), 3, 0)
            product_layout.addWidget(QLabel(self.product_info.get('validade', 'N/A')), 3, 1)
            
            # Posição atual
            product_layout.addWidget(QLabel("Posição Atual:"), 4, 0)
            pos_text = f"X: {self.product_info.get('eixo_x', 0)} mm, Z: {self.product_info.get('eixo_z', 0)} mm"
            product_layout.addWidget(QLabel(pos_text), 4, 1)
            
            product_group.setLayout(product_layout)
            layout.addWidget(product_group)
        else:
            # Produto não encontrado
            no_product_label = QLabel("Nenhum produto encontrado nesta posição")
            no_product_label.setStyleSheet("""
                QLabel {
                    color: #FF5722;
                    font-weight: bold;
                    padding: 20px;
                    border: 2px solid #FF5722;
                    border-radius: 5px;
                    background-color: #FFEBEE;
                }
            """)
            no_product_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(no_product_label)
        
        # Informações da ação
        action_group = QGroupBox("Detalhes da Ação")
        action_layout = QGridLayout()
        
        action_layout.addWidget(QLabel("Ação:"), 0, 0)
        action_text = f"{self.action_type.title()} Produto"
        action_layout.addWidget(QLabel(action_text), 0, 1)
        
        action_layout.addWidget(QLabel("Posição:"), 1, 0)
        pos_text = f"X: {self.position[0]} mm, Z: {self.position[1]} mm"
        action_layout.addWidget(QLabel(pos_text), 1, 1)
        
        action_layout.addWidget(QLabel("Data/Hora:"), 2, 0)
        from datetime import datetime
        now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        action_layout.addWidget(QLabel(now), 2, 1)
        
        action_group.setLayout(action_layout)
        layout.addWidget(action_group)
        
        # Avisos
        if self.action_type == 'guardar' and self.product_info:
            warning_label = QLabel("⚠️ ATENÇÃO: Já existe um produto nesta posição!")
            warning_label.setStyleSheet("""
                QLabel {
                    color: #FF9800;
                    font-weight: bold;
                    padding: 10px;
                    border: 2px solid #FF9800;
                    border-radius: 5px;
                    background-color: #FFF3E0;
                }
            """)
            warning_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(warning_label)
        
        # Botões
        button_layout = QHBoxLayout()
        
        self.cancel_btn = QPushButton("Cancelar")
        self.cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #757575;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #616161;
            }
            QPushButton:pressed {
                background-color: #424242;
            }
        """)
        
        self.confirm_btn = QPushButton(f"Confirmar {self.action_type.title()}")
        if self.action_type == 'guardar':
            self.confirm_btn.setStyleSheet("""
                QPushButton {
                    background-color: #4CAF50;
                    color: white;
                    border: none;
                    padding: 10px 20px;
                    border-radius: 5px;
                    font-weight: bold;
                    min-width: 100px;
                }
                QPushButton:hover {
                    background-color: #45a049;
                }
                QPushButton:pressed {
                    background-color: #3d8b40;
                }
            """)
        else:  # retirar
            self.confirm_btn.setStyleSheet("""
                QPushButton {
                    background-color: #FF9800;
                    color: white;
                    border: none;
                    padding: 10px 20px;
                    border-radius: 5px;
                    font-weight: bold;
                    min-width: 100px;
                }
                QPushButton:hover {
                    background-color: #F57C00;
                }
                QPushButton:pressed {
                    background-color: #E65100;
                }
            """)
        
        button_layout.addStretch()
        button_layout.addWidget(self.cancel_btn)
        button_layout.addWidget(self.confirm_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
        
    def setup_connections(self):
        """Configura as conexões de sinais."""
        self.cancel_btn.clicked.connect(self.reject)
        self.confirm_btn.clicked.connect(self.accept)
        
    def accept(self):
        """Handler para confirmação."""
        self.confirmed.emit()
        super().accept()
        
    def reject(self):
        """Handler para cancelamento."""
        self.cancelled.emit()
        super().reject() 