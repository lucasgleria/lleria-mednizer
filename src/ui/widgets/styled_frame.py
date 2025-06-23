"""
Frame Estilizado
==============

Este módulo contém a classe do frame estilizado.
"""

from PyQt5.QtWidgets import QFrame, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt

class StyledFrame(QFrame):
    """Frame estilizado."""
    
    def __init__(self, title: str = "", parent=None):
        """Inicializa o frame."""
        super().__init__(parent)
        
        # Configura o frame
        self.setFrameStyle(QFrame.StyledPanel | QFrame.Raised)
        self.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #BDBDBD;
                border-radius: 4px;
                margin: 5px;
            }
        """)
        
        # Cria o layout
        self._layout = QVBoxLayout()
        self._layout.setContentsMargins(10, 10, 10, 10)
        self._layout.setSpacing(5)
        
        # Adiciona o título
        if title:
            self.title_label = QLabel(title, self)
            self.title_label.setStyleSheet("""
                QLabel {
                    color: #424242;
                    font-size: 14px;
                    font-weight: bold;
                    padding: 5px;
                }
            """)
            self._layout.addWidget(self.title_label)
            
        # Define o layout do frame
        self.setLayout(self._layout)
            
    def addWidget(self, widget):
        """Adiciona um widget ao frame."""
        self._layout.addWidget(widget)
        
    def addLayout(self, layout):
        """Adiciona um layout ao frame."""
        self._layout.addLayout(layout)
        
    def addStretch(self, stretch=0):
        """Adiciona um espaço flexível ao frame."""
        self._layout.addStretch(stretch)
        
    def setSpacing(self, spacing):
        """Define o espaçamento entre os widgets."""
        self._layout.setSpacing(spacing)
        
    def setContentsMargins(self, left, top, right, bottom):
        """Define as margens do frame."""
        self._layout.setContentsMargins(left, top, right, bottom) 