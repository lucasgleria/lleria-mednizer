from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel,
                             QScrollArea, QWidget, QPushButton)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QPixmap, QImage, QTransform

from .widgets import (StyledButton, ImageLabel, StyledFrame, StyledLabel)
from .styles import Styles

class PreviewWindow(QDialog):
    """Janela de preview de imagem."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Preview")
        self.setMinimumSize(800, 600)
        self.setup_ui()
        
    def setup_ui(self):
        """Configura a interface."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Frame superior
        top_frame = StyledFrame()
        top_layout = QHBoxLayout(top_frame)
        top_layout.setContentsMargins(5, 5, 5, 5)
        
        # Informações
        self.info_label = StyledLabel()
        top_layout.addWidget(self.info_label)
        top_layout.addStretch()
        
        # Botões
        self.zoom_in_button = StyledButton("+")
        self.zoom_out_button = StyledButton("-")
        self.rotate_button = StyledButton("Rotacionar")
        
        top_layout.addWidget(self.zoom_in_button)
        top_layout.addWidget(self.zoom_out_button)
        top_layout.addWidget(self.rotate_button)
        
        layout.addWidget(top_frame)
        
        # Área de scroll
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        # Widget de conteúdo
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setAlignment(Qt.AlignCenter)
        
        # Label da imagem
        self.image_label = ImageLabel()
        content_layout.addWidget(self.image_label)
        
        scroll_area.setWidget(content_widget)
        layout.addWidget(scroll_area)
        
        # Frame inferior
        bottom_frame = StyledFrame()
        bottom_layout = QHBoxLayout(bottom_frame)
        bottom_layout.setContentsMargins(5, 5, 5, 5)
        
        # Status
        self.status_label = StyledLabel()
        bottom_layout.addWidget(self.status_label)
        bottom_layout.addStretch()
        
        # Botões
        self.close_button = StyledButton("Fechar")
        bottom_layout.addWidget(self.close_button)
        
        layout.addWidget(bottom_frame)
        
        # Conecta sinais
        self.zoom_in_button.clicked.connect(self.zoom_in)
        self.zoom_out_button.clicked.connect(self.zoom_out)
        self.rotate_button.clicked.connect(self.rotate)
        self.close_button.clicked.connect(self.close)
        
        # Variáveis de controle
        self.zoom_factor = 1.0
        self.rotation = 0
        
    def set_image(self, image_path, info=""):
        """Define a imagem a ser exibida."""
        self.image_label.set_image(image_path)
        self.info_label.setText(info)
        
    def set_status(self, text):
        """Define o texto de status."""
        self.status_label.setText(text)
        
    def zoom_in(self):
        """Aumenta o zoom."""
        self.zoom_factor *= 1.2
        self._update_zoom()
        
    def zoom_out(self):
        """Diminui o zoom."""
        self.zoom_factor /= 1.2
        self._update_zoom()
        
    def rotate(self):
        """Rotaciona a imagem."""
        self.rotation = (self.rotation + 90) % 360
        self._update_rotation()
        
    def _update_zoom(self):
        """Atualiza o zoom da imagem."""
        if hasattr(self.image_label, 'pixmap'):
            pixmap = self.image_label.pixmap()
            scaled_size = QSize(
                int(pixmap.width() * self.zoom_factor),
                int(pixmap.height() * self.zoom_factor)
            )
            scaled_pixmap = pixmap.scaled(
                scaled_size,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.image_label.setPixmap(scaled_pixmap)
            
    def _update_rotation(self):
        """Atualiza a rotação da imagem."""
        if hasattr(self.image_label, 'pixmap'):
            pixmap = self.image_label.pixmap()
            rotated_pixmap = pixmap.transformed(
                QTransform().rotate(self.rotation),
                Qt.SmoothTransformation
            )
            self.image_label.setPixmap(rotated_pixmap) 