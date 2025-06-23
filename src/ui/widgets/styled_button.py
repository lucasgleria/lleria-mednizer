"""
Botão Estilizado
==============

Este módulo contém a classe do botão estilizado.
"""

from PyQt5.QtWidgets import QPushButton
from PyQt5.QtCore import Qt

class StyledButton(QPushButton):
    """Botão estilizado."""
    
    def __init__(self, text: str = "", parent=None):
        """Inicializa o botão."""
        super().__init__(parent)
        self.setText(text)
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(30)
        self.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 5px 15px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
            QPushButton:disabled {
                background-color: #BDBDBD;
            }
        """) 