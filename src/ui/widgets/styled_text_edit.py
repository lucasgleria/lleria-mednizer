"""
Editor de Texto Estilizado
========================

Este módulo contém o editor de texto estilizado da interface.
"""

from PySide6.QtWidgets import QTextEdit
from PySide6.QtCore import Qt

class StyledTextEdit(QTextEdit):
    """Editor de texto estilizado."""
    
    def __init__(self, parent=None):
        """Inicializa o editor."""
        super().__init__(parent)
        self.setReadOnly(True)
        self.setLineWrapMode(QTextEdit.WidgetWidth)
        self.setStyleSheet("""
            QTextEdit {
                background-color: #ffffff;
                color: #333333;
                font-family: Consolas, Monaco, monospace;
                font-size: 12px;
                border: 1px solid #cccccc;
                padding: 4px;
            }
        """)
        
    def append(self, text: str):
        """Adiciona texto ao final do editor."""
        self.moveCursor(self.End)
        self.insertPlainText(text + "\n")
        self.ensureCursorVisible()
        
    def clear(self):
        """Limpa o conteúdo do editor."""
        super().clear()
        self.setStyleSheet("""
            QTextEdit {
                background-color: #ffffff;
                color: #333333;
                font-family: Consolas, Monaco, monospace;
                font-size: 12px;
                border: 1px solid #cccccc;
                padding: 4px;
            }
        """) 