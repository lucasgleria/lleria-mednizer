"""
Janela Visualizadora de PDF
==========================

Este módulo contém a janela para exibir arquivos PDF.
"""

from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QScrollArea,
    QMessageBox, QWidget
)
from PyQt5.QtGui import QImage, QPixmap, QPainter
from PyQt5.QtCore import Qt
import fitz  # PyMuPDF
import webbrowser
import pathlib

class PDFViewerWindow(QDialog):
    """Janela para visualizar arquivos PDF."""
    
    def __init__(self, pdf_path: str, parent=None):
        """Inicializa o visualizador de PDF."""
        super().__init__(parent)
        self.pdf_path = pdf_path
        self.doc = None
        self.current_page = 0
        
        self.setup_ui()
        self.load_pdf()

    def setup_ui(self):
        """Configura a interface da janela."""
        self.setWindowTitle("Visualizador de PDF - Nota Fiscal")
        self.setMinimumSize(800, 900)
        self.setStyleSheet("background-color: #e0e0e0;")

        main_layout = QVBoxLayout(self)

        # Painel de controle (navegação)
        control_layout = QHBoxLayout()
        self.prev_btn = QPushButton("⬅️ Anterior")
        self.next_btn = QPushButton("➡️ Próxima")
        self.page_label = QLabel("Página: 0 / 0")
        
        control_layout.addWidget(self.prev_btn)
        control_layout.addStretch()
        control_layout.addWidget(self.page_label)
        control_layout.addStretch()
        control_layout.addWidget(self.next_btn)
        
        main_layout.addLayout(control_layout)

        # Área de visualização do PDF
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.scroll_area.setWidget(self.image_label)
        
        main_layout.addWidget(self.scroll_area)
        
        # Botão para abrir no navegador
        self.open_browser_btn = QPushButton("🌐 Abrir no Navegador")
        main_layout.addWidget(self.open_browser_btn, 0, Qt.AlignCenter)

        # Conectar botões
        self.prev_btn.clicked.connect(self.show_prev_page)
        self.next_btn.clicked.connect(self.show_next_page)
        self.open_browser_btn.clicked.connect(self.open_in_browser)

    def load_pdf(self):
        """Carrega o documento PDF."""
        try:
            self.doc = fitz.open(self.pdf_path)
            if self.doc.page_count > 0:
                self.show_page(0)
            else:
                QMessageBox.warning(self, "PDF Vazio", "O arquivo PDF selecionado não contém páginas.")
        except Exception as e:
            QMessageBox.critical(self, "Erro ao Abrir PDF", f"Não foi possível carregar o arquivo PDF: {e}")
            self.close()

    def open_in_browser(self):
        """Abre o arquivo PDF no navegador padrão do sistema."""
        try:
            # Garante que o caminho é absoluto e formata como URL
            pdf_path_url = pathlib.Path(self.pdf_path).as_uri()
            webbrowser.open(pdf_path_url)
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Não foi possível abrir o PDF no navegador: {e}")

    def show_page(self, page_num):
        """Exibe uma página específica do PDF."""
        if not self.doc or not (0 <= page_num < self.doc.page_count):
            return
            
        self.current_page = page_num
        
        page = self.doc.load_page(page_num)
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # Aumenta a resolução
        img = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(img)
        
        self.image_label.setPixmap(pixmap)
        self.update_page_label()
        self.update_nav_buttons()

    def show_prev_page(self):
        """Mostra a página anterior."""
        self.show_page(self.current_page - 1)

    def show_next_page(self):
        """Mostra a próxima página."""
        self.show_page(self.current_page + 1)

    def update_page_label(self):
        """Atualiza o rótulo com o número da página."""
        if self.doc:
            self.page_label.setText(f"Página: {self.current_page + 1} / {self.doc.page_count}")

    def update_nav_buttons(self):
        """Atualiza o estado dos botões de navegação."""
        if self.doc:
            self.prev_btn.setEnabled(self.current_page > 0)
            self.next_btn.setEnabled(self.current_page < self.doc.page_count - 1)

    def closeEvent(self, event):
        """Fecha o documento PDF ao fechar a janela."""
        if self.doc:
            self.doc.close()
        event.accept() 