"""
Janela de Detalhes do Produto
=============================

Este módulo contém a janela para exibir os detalhes de um produto.
"""

from PyQt5.QtWidgets import (
    QDialog, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QGroupBox, QGridLayout, QMessageBox
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

from .widgets import StyledButton, ImageLabel
import os
from .pdf_viewer_window import PDFViewerWindow

class ProductDetailWindow(QDialog):
    """Janela para exibir os detalhes de um produto."""

    # Sinais para notificar a janela pai sobre uma ação do usuário
    edit_requested = pyqtSignal(dict)
    delete_requested = pyqtSignal(dict)
    guard_requested = pyqtSignal(dict)
    retire_requested = pyqtSignal(dict)

    def __init__(self, produto: dict, parent=None):
        """Inicializa a janela de detalhes."""
        super().__init__(parent)
        self.produto = produto
        
        self.setup_ui()
        self.populate_data()

    def setup_ui(self):
        """Configura a interface da janela."""
        self.setWindowTitle(f"Detalhes de - {self.produto.get('nome', 'Produto')}")
        self.setMinimumSize(700, 550)
        self.setStyleSheet("background-color: #f5f5f5;")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Layout dividido
        content_layout = QHBoxLayout()
        left_panel = QVBoxLayout()
        right_panel = QVBoxLayout()

        # --- Painel Esquerdo: Informações ---
        info_group = QGroupBox("Informações do Produto")
        info_layout = QGridLayout()
        info_layout.setSpacing(10)
        
        # Labels para os dados
        self.nome_val = self.create_info_label()
        self.registro_val = self.create_info_label()
        self.validade_val = self.create_info_label()
        self.posicao_val = self.create_info_label()
        self.quantidade_val = self.create_info_label()
        self.criacao_val = self.create_info_label()

        info_layout.addWidget(QLabel("Nome:"), 0, 0)
        info_layout.addWidget(self.nome_val, 0, 1)
        info_layout.addWidget(QLabel("Registro:"), 1, 0)
        info_layout.addWidget(self.registro_val, 1, 1)
        info_layout.addWidget(QLabel("Validade:"), 2, 0)
        info_layout.addWidget(self.validade_val, 2, 1)
        info_layout.addWidget(QLabel("Posição (X, Z):"), 3, 0)
        info_layout.addWidget(self.posicao_val, 3, 1)
        info_layout.addWidget(QLabel("Quantidade:"), 4, 0)
        info_layout.addWidget(self.quantidade_val, 4, 1)
        info_layout.addWidget(QLabel("Data de Cadastro:"), 5, 0)
        info_layout.addWidget(self.criacao_val, 5, 1)
        
        info_group.setLayout(info_layout)
        left_panel.addWidget(info_group)
        left_panel.addStretch()

        # --- Painel Direito: Imagem e Ações ---
        image_group = QGroupBox("Imagem do Produto")
        image_layout = QVBoxLayout()
        self.image_label = ImageLabel("Sem imagem disponível")
        self.image_label.setFixedSize(300, 300)
        image_layout.addWidget(self.image_label, alignment=Qt.AlignCenter)
        image_group.setLayout(image_layout)
        right_panel.addWidget(image_group)
        right_panel.addStretch()

        content_layout.addLayout(left_panel, 1)
        content_layout.addLayout(right_panel, 1)
        main_layout.addLayout(content_layout)
        
        # --- Botões de Ação ---
        action_group = QGroupBox("Ações")
        actions_layout = QHBoxLayout()
        actions_layout.setSpacing(15)

        self.edit_btn = StyledButton("✏️ Editar")
        self.delete_btn = StyledButton("🗑️ Excluir")
        self.guard_btn = StyledButton("📦 Guardar")
        self.retire_btn = StyledButton("📤 Retirar")
        self.view_pdf_btn = StyledButton("📄 Ver Nota Fiscal")

        self.delete_btn.setStyleSheet("background-color: #d9534f; color: white;")

        actions_layout.addWidget(self.edit_btn)
        actions_layout.addWidget(self.delete_btn)
        actions_layout.addWidget(self.guard_btn)
        actions_layout.addWidget(self.retire_btn)
        actions_layout.addStretch()
        actions_layout.addWidget(self.view_pdf_btn)
        
        action_group.setLayout(actions_layout)
        main_layout.addWidget(action_group)

        # Conectar sinais dos botões
        self.edit_btn.clicked.connect(self.on_edit)
        self.delete_btn.clicked.connect(self.on_delete)
        self.guard_btn.clicked.connect(self.on_guard)
        self.retire_btn.clicked.connect(self.on_retire)
        self.view_pdf_btn.clicked.connect(self.on_view_pdf)

    def create_info_label(self):
        """Cria um QLabel estilizado para exibir informações."""
        label = QLabel("N/A")
        label.setFont(QFont("Segoe UI", 10))
        label.setStyleSheet("padding: 5px; background-color: white; border-radius: 3px;")
        label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        return label

    def populate_data(self):
        """Preenche a janela com os dados do produto."""
        self.nome_val.setText(self.produto.get('nome', 'N/A'))
        self.registro_val.setText(self.produto.get('registro', 'N/A'))
        self.validade_val.setText(self.produto.get('validade', 'N/A'))
        
        pos_x = self.produto.get('eixo_x', 'N/A')
        pos_z = self.produto.get('eixo_z', 'N/A')
        self.posicao_val.setText(f"{pos_x} mm, {pos_z} mm")
        
        qtd = self.produto.get('quantidade', 'N/A')
        medida = self.produto.get('medida', '')
        self.quantidade_val.setText(f"{qtd} {medida}")

        self.criacao_val.setText(self.produto.get('data_criacao', 'N/A'))
        
        image_path = self.produto.get('path_imagem')
        if image_path and os.path.exists(image_path):
            self.image_label.load_image(image_path)
        else:
            self.image_label.setText("Sem imagem")
            self.image_label.setAlignment(Qt.AlignCenter)

        # Habilita ou desabilita o botão de ver PDF
        pdf_path = self.produto.get('nota_fiscal_pdf_path')
        self.view_pdf_btn.setEnabled(bool(pdf_path and os.path.exists(pdf_path)))

    def on_edit(self):
        self.edit_requested.emit(self.produto)
        self.accept()

    def on_delete(self):
        reply = QMessageBox.question(self, 'Confirmar Exclusão', 
                                     f"Tem certeza que deseja excluir o produto '{self.produto.get('nome')}'?",
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.delete_requested.emit(self.produto)
            self.accept()

    def on_guard(self):
        self.guard_requested.emit(self.produto)
        self.accept()

    def on_retire(self):
        self.retire_requested.emit(self.produto)
        self.accept()

    def on_view_pdf(self):
        """Abre o visualizador de PDF."""
        pdf_path = self.produto.get('nota_fiscal_pdf_path')
        if not pdf_path or not os.path.exists(pdf_path):
            QMessageBox.warning(self, "PDF não encontrado", "O arquivo da nota fiscal não foi encontrado ou não está cadastrado.")
            return

        try:
            viewer = PDFViewerWindow(pdf_path, self)
            viewer.exec_()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Não foi possível abrir o visualizador de PDF: {e}") 