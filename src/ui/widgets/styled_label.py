"""
Label Estilizado
==============

Este módulo contém o label estilizado da interface.
"""

from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Qt

class StyledLabel(QLabel):
    """Label estilizado."""
    
    def __init__(self, text: str = "", parent=None):
        """Inicializa o label."""
        super().__init__(text, parent)
        self.setWordWrap(True)
        self.setTextFormat(Qt.PlainText)
        self.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.setStyleSheet("""
            QLabel {
                color: #333333;
                font-size: 12px;
                padding: 2px;
            }
        """) 