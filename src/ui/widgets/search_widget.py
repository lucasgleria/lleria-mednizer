"""
Widget de Busca
=============

Este módulo contém o widget de busca da interface.
"""

from PySide6.QtWidgets import QWidget, QHBoxLayout, QLineEdit, QPushButton
from PySide6.QtCore import Qt, Signal

class SearchWidget(QWidget):
    """Widget de busca."""
    
    search_requested = Signal(str)
    
    def __init__(self, parent=None):
        """Inicializa o widget."""
        super().__init__(parent)
        
        # Layout
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Campo de busca
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Buscar...")
        self.search_input.returnPressed.connect(self._on_search)
        layout.addWidget(self.search_input)
        
        # Botão de busca
        self.search_button = QPushButton("Buscar")
        self.search_button.clicked.connect(self._on_search)
        layout.addWidget(self.search_button)
        
    def _on_search(self):
        """Executa a busca."""
        text = self.search_input.text().strip()
        if text:
            self.search_requested.emit(text) 