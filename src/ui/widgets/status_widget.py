"""
Widget de Status
=============

Este módulo contém a classe do widget de status.
"""

from PyQt5.QtWidgets import QWidget, QHBoxLayout, QLabel
from PyQt5.QtCore import Qt

class StatusWidget(QWidget):
    """Widget para exibir o status do sistema."""
    
    def __init__(self, parent=None):
        """Inicializa o widget."""
        super().__init__(parent)
        
        # Cria o layout
        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(5, 5, 5, 5)
        self.layout.setSpacing(10)
        
        # Cria o label de status
        self.status_label = QLabel("", self)
        self.status_label.setStyleSheet("""
            QLabel {
                color: #424242;
                font-size: 12px;
            }
        """)
        self.layout.addWidget(self.status_label)
        
        # Cria o label de erro
        self.error_label = QLabel("", self)
        self.error_label.setStyleSheet("""
            QLabel {
                color: #D32F2F;
                font-size: 12px;
            }
        """)
        self.error_label.setVisible(False)
        self.layout.addWidget(self.error_label)
        
        # Adiciona um espaço flexível
        self.layout.addStretch()
        
    def set_status(self, message: str):
        """Define a mensagem de status."""
        self.status_label.setText(message)
        self.error_label.setVisible(False)
        
    def set_error(self, message: str):
        """Define a mensagem de erro."""
        self.error_label.setText(message)
        self.error_label.setVisible(True)
        
    def clear(self):
        """Limpa as mensagens."""
        self.status_label.clear()
        self.error_label.clear()
        self.error_label.setVisible(False) 