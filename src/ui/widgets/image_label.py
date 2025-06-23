"""
Label de Imagem
============

Este módulo contém a classe do label de imagem.
"""

from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QPixmap, QImage

class ImageLabel(QLabel):
    """Label para exibir imagens."""
    
    def __init__(self, parent=None):
        """Inicializa o label."""
        super().__init__(parent)
        
        # Configura o label
        self.setAlignment(Qt.AlignCenter)
        self.setMinimumSize(400, 300)
        self.setStyleSheet("""
            QLabel {
                background-color: #F5F5F5;
                border: 1px dashed #BDBDBD;
                border-radius: 4px;
            }
        """)
        
        # Armazena a imagem
        self._image = None
        self._pixmap = None
        
    def load_image(self, filepath: str) -> bool:
        """Carrega uma imagem do arquivo."""
        try:
            # Carrega a imagem
            self._image = QImage(filepath)
            if self._image.isNull():
                raise Exception("Erro ao carregar imagem")
                
            # Cria o pixmap
            self._pixmap = QPixmap.fromImage(self._image)
            
            # Redimensiona mantendo a proporção
            self._resize_pixmap()
            
            return True
            
        except Exception as e:
            print(f"Erro ao carregar imagem: {str(e)}")
            return False
            
    def has_image(self) -> bool:
        """Verifica se há uma imagem carregada."""
        return self._image is not None and not self._image.isNull()
        
    def get_image(self) -> QImage:
        """Retorna a imagem carregada."""
        return self._image
        
    def clear_image(self):
        """Limpa a imagem."""
        self._image = None
        self._pixmap = None
        self.clear()
        
    def resizeEvent(self, event):
        """Evento de redimensionamento."""
        super().resizeEvent(event)
        if self._pixmap:
            self._resize_pixmap()
            
    def _resize_pixmap(self):
        """Redimensiona o pixmap mantendo a proporção."""
        if not self._pixmap:
            return
            
        # Obtém o tamanho disponível
        available_size = self.size()
        
        # Redimensiona mantendo a proporção
        scaled_pixmap = self._pixmap.scaled(
            available_size,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        
        # Define o pixmap
        self.setPixmap(scaled_pixmap) 