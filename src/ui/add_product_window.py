"""
Janela de Adicionar Produto
==========================

Este módulo contém a janela para adicionar novos produtos.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QComboBox, QFileDialog, QMessageBox,
    QGroupBox, QGridLayout, QSpinBox, QTextEdit
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QPixmap, QFont

from .widgets import StyledButton, ImageLabel
from .styles import Styles
from src.services.ocr_service import OCRService
from src.database.database import adicionar_produto
from src.config.constants import MEDIDA_KEYWORDS
import os
from src.utils.logger import get_logger

class AddProductWindow(QMainWindow):
    """Janela para adicionar produtos."""
    
    # Sinais
    product_added = pyqtSignal()
    
    def __init__(self, ocr_service: OCRService, parent=None):
        """Inicializa a janela."""
        super().__init__(parent)
        self.ocr_service = ocr_service
        self.logger = get_logger(__name__)
        self.image_path = None
        self.pdf_path = None
        self.setup_ui()
        
    def setup_ui(self):
        """Configura a interface da janela."""
        self.setWindowTitle("Adicionar Produto - Mednizer")
        self.setMinimumSize(800, 600)
        self.setStyleSheet(Styles.get_application_style())
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Título
        title_label = QLabel("Adicionar Novo Produto")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;
                color: #1976D2;
                padding: 10px;
            }
        """)
        layout.addWidget(title_label)
        
        # Splitter para organizar os campos
        from PyQt5.QtWidgets import QSplitter
        main_splitter = QSplitter(Qt.Horizontal)
        
        # Painel esquerdo - Campos do produto
        left_panel = QWidget()
        left_layout = QVBoxLayout()
        
        # Grupo de Informações Básicas
        basic_group = QGroupBox("Informações Básicas")
        basic_layout = QGridLayout()
        
        # Nome
        basic_layout.addWidget(QLabel("Nome:"), 0, 0)
        self.nome_input = QLineEdit()
        self.nome_input.setPlaceholderText("Nome do medicamento")
        basic_layout.addWidget(self.nome_input, 0, 1)
        
        # Registro
        basic_layout.addWidget(QLabel("Registro:"), 1, 0)
        self.registro_input = QLineEdit()
        self.registro_input.setPlaceholderText("Número de registro")
        basic_layout.addWidget(self.registro_input, 1, 1)
        
        # Validade
        basic_layout.addWidget(QLabel("Validade:"), 2, 0)
        self.validade_input = QLineEdit()
        self.validade_input.setPlaceholderText("DD/MM/AAAA")
        basic_layout.addWidget(self.validade_input, 2, 1)
        
        basic_group.setLayout(basic_layout)
        left_layout.addWidget(basic_group)
        
        # Grupo de Posicionamento
        position_group = QGroupBox("Posicionamento")
        position_layout = QGridLayout()
        
        # Eixo X
        position_layout.addWidget(QLabel("Eixo X:"), 0, 0)
        self.eixo_x_input = QSpinBox()
        self.eixo_x_input.setRange(-1000, 1000)
        self.eixo_x_input.setSuffix(" mm")
        position_layout.addWidget(self.eixo_x_input, 0, 1)
        
        # Eixo Z
        position_layout.addWidget(QLabel("Eixo Z:"), 1, 0)
        self.eixo_z_input = QSpinBox()
        self.eixo_z_input.setRange(-1000, 1000)
        self.eixo_z_input.setSuffix(" mm")
        position_layout.addWidget(self.eixo_z_input, 1, 1)
        
        position_group.setLayout(position_layout)
        left_layout.addWidget(position_group)
        
        # Grupo de Quantidade
        quantity_group = QGroupBox("Quantidade")
        quantity_layout = QGridLayout()
        
        # Quantidade
        quantity_layout.addWidget(QLabel("Quantidade:"), 0, 0)
        self.quantidade_input = QSpinBox()
        self.quantidade_input.setRange(1, 999999)
        quantity_layout.addWidget(self.quantidade_input, 0, 1)
        
        # Medida
        quantity_layout.addWidget(QLabel("Medida:"), 1, 0)
        self.medida_combo = QComboBox()
        self.medida_combo.addItems(MEDIDA_KEYWORDS)
        quantity_layout.addWidget(self.medida_combo, 1, 1)
        
        quantity_group.setLayout(quantity_layout)
        left_layout.addWidget(quantity_group)
        
        left_panel.setLayout(left_layout)
        
        # Painel direito - Arquivos e Preview
        right_panel = QWidget()
        right_layout = QVBoxLayout()
        
        # Grupo de Imagem
        image_group = QGroupBox("Imagem do Produto")
        image_layout = QVBoxLayout()
        
        # Botões de imagem
        image_buttons_layout = QHBoxLayout()
        
        self.select_image_btn = StyledButton("📷 Selecionar Imagem")
        self.select_image_btn.clicked.connect(self.select_image)
        image_buttons_layout.addWidget(self.select_image_btn)
        
        self.clear_image_btn = StyledButton("🗑️ Limpar Imagem")
        self.clear_image_btn.clicked.connect(self.clear_image)
        image_buttons_layout.addWidget(self.clear_image_btn)
        
        image_layout.addLayout(image_buttons_layout)
        
        # Preview da imagem
        self.image_preview = ImageLabel()
        self.image_preview.setMinimumSize(200, 200)
        self.image_preview.setStyleSheet("""
            QLabel {
                border: 2px dashed #BDBDBD;
                border-radius: 5px;
                background-color: #F5F5F5;
            }
        """)
        image_layout.addWidget(self.image_preview)
        
        # Botão OCR
        self.ocr_btn = StyledButton("🔍 Extrair Dados com OCR")
        self.ocr_btn.clicked.connect(self.extract_data_with_ocr)
        self.ocr_btn.setEnabled(False)
        image_layout.addWidget(self.ocr_btn)
        
        image_group.setLayout(image_layout)
        right_layout.addWidget(image_group)
        
        # Grupo de PDF
        pdf_group = QGroupBox("Nota Fiscal (PDF)")
        pdf_layout = QVBoxLayout()
        
        # Botão de seleção de PDF
        self.select_pdf_btn = StyledButton("📄 Selecionar PDF")
        self.select_pdf_btn.clicked.connect(self.select_pdf)
        pdf_layout.addWidget(self.select_pdf_btn)
        
        # Caminho do PDF
        self.pdf_path_label = QLabel("Nenhum PDF selecionado")
        self.pdf_path_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                background-color: #F5F5F5;
                border: 1px solid #E0E0E0;
                border-radius: 3px;
                color: #666;
            }
        """)
        pdf_layout.addWidget(self.pdf_path_label)
        
        pdf_group.setLayout(pdf_layout)
        right_layout.addWidget(pdf_group)
        
        right_panel.setLayout(right_layout)
        
        # Adiciona painéis ao splitter
        main_splitter.addWidget(left_panel)
        main_splitter.addWidget(right_panel)
        main_splitter.setSizes([400, 400])
        
        layout.addWidget(main_splitter)
        
        # Botões de ação
        action_layout = QHBoxLayout()
        
        self.clear_all_btn = StyledButton("🗑️ Limpar Tudo")
        self.clear_all_btn.clicked.connect(self.clear_all)
        self.clear_all_btn.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
        """)
        
        self.add_btn = StyledButton("➕ Adicionar Produto")
        self.add_btn.clicked.connect(self.add_product)
        self.add_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        
        action_layout.addWidget(self.clear_all_btn)
        action_layout.addStretch()
        action_layout.addWidget(self.add_btn)
        
        layout.addLayout(action_layout)
        
        central_widget.setLayout(layout)
        
    def select_image(self):
        """Seleciona uma imagem."""
        try:
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Selecionar Imagem", "", 
                "Imagens (*.png *.jpg *.jpeg *.bmp *.tiff)"
            )
            
            if file_path:
                self.image_path = file_path
                self.image_preview.load_image(file_path)
                self.ocr_btn.setEnabled(True)
                
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao selecionar imagem: {str(e)}")
            
    def clear_image(self):
        """Limpa a imagem selecionada."""
        self.image_path = None
        self.image_preview.clear_image()
        self.ocr_btn.setEnabled(False)
        
    def select_pdf(self):
        """Abre um QFileDialog para selecionar um arquivo PDF."""
        options = QFileDialog.Options()
        options |= QFileDialog.ReadOnly
        pdf_path, _ = QFileDialog.getOpenFileName(
            self,
            "Selecionar Nota Fiscal (PDF)",
            "",
            "Arquivos PDF (*.pdf);;Todos os Arquivos (*)",
            options=options
        )
        if pdf_path:
            self.pdf_path = pdf_path
            self.pdf_path_label.setText(os.path.basename(pdf_path))
            self.pdf_path_label.setToolTip(pdf_path)

    def extract_data_with_ocr(self):
        """
        Inicia o processo de OCR na imagem selecionada e preenche os campos
        do formulário com os dados extraídos.
        """
        if not self.image_path:
            QMessageBox.warning(self, "Nenhuma Imagem", "Por favor, selecione uma imagem primeiro.")
            return

        try:
            # Mostra uma mensagem de que o processo está em andamento
            QMessageBox.information(self, "Processando", "Extraindo dados da imagem com OCR. Isso pode levar um momento...")
            
            # Inicializa e executa o serviço de OCR
            if not self.ocr_service.initialized:
                if not self.ocr_service.initialize():
                    QMessageBox.critical(self, "Erro de OCR", "Não foi possível inicializar o serviço de OCR.")
                    return

            # Usa a nova função que retorna dados estruturados
            result = self.ocr_service.extract_text_from_image(self.image_path, self)

            # Processa o resultado usando a nova função
            self.process_ocr_result(result)

        except Exception as e:
            QMessageBox.critical(self, "Erro Inesperado", f"Ocorreu um erro durante o processo de OCR: {e}")
        finally:
            # Garante que o serviço seja finalizado
            self.ocr_service.finalize()
            
    def clear_all(self):
        """Limpa todos os campos do formulário."""
        self.nome_input.clear()
        self.registro_input.clear()
        self.validade_input.clear()
        self.eixo_x_input.setValue(0)
        self.eixo_z_input.setValue(0)
        self.quantidade_input.setValue(1)
        self.medida_combo.setCurrentIndex(0)
        self.clear_image()
        self.pdf_path = None
        self.pdf_path_label.setText("Nenhum PDF selecionado")
        
    def add_product(self):
        """Adiciona o produto ao banco de dados."""
        try:
            # Validação dos campos obrigatórios
            nome = self.nome_input.text().strip()
            registro = self.registro_input.text().strip()
            validade = self.validade_input.text().strip()
            eixo_x = self.eixo_x_input.value()
            eixo_z = self.eixo_z_input.value()
            quantidade = self.quantidade_input.value()
            medida = self.medida_combo.currentText()
            
            if not nome:
                QMessageBox.warning(self, "Erro", "Campo Nome é obrigatório!")
                return
                
            if not registro:
                QMessageBox.warning(self, "Erro", "Campo Registro é obrigatório!")
                return
                
            if not validade:
                QMessageBox.warning(self, "Erro", "Campo Validade é obrigatório!")
                return
                
            if not self.pdf_path:
                QMessageBox.warning(self, "Erro", "Selecione um arquivo PDF!")
                return
                
            # Adiciona o produto
            success = adicionar_produto(
                nome=nome,
                registro=registro,
                validade=validade,
                eixo_x=str(eixo_x),
                eixo_z=str(eixo_z),
                quantidade=quantidade,
                medida=medida,
                nota_fiscal_pdf_path=self.pdf_path,
                path_imagem=self.image_path
            )
            
            if success:
                QMessageBox.information(self, "Sucesso", f"Produto {nome} adicionado com sucesso!")
                self.product_added.emit()
                self.clear_all()
            else:
                QMessageBox.critical(self, "Erro", "Erro ao adicionar produto!")
                
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao adicionar produto: {str(e)}")
            
    def closeEvent(self, event):
        """Handler para fechamento da janela."""
        event.accept()

    def process_ocr_result(self, result):
        """Processa o resultado do OCR e preenche os campos."""
        try:
            if result.get('erro'):
                QMessageBox.warning(self, "Erro OCR", f"Erro na extração: {result['erro']}")
                return
            
            # Preenche os campos com os dados extraídos
            filled_fields = []
            
            if result.get('nome'):
                self.nome_input.setText(result['nome'])
                filled_fields.append(f"Nome: {result['nome']}")
                self.logger.info(f"Nome extraído: {result['nome']}")
                
                # Se encontrou múltiplos nomes, mostra informação
                if result.get('nomes_encontrados') and len(result['nomes_encontrados']) > 1:
                    QMessageBox.information(
                        self, 
                        "Múltiplos Resultados", 
                        f"Encontrados {len(result['nomes_encontrados'])} possíveis nomes.\n"
                        f"Selecionado: {result['nome']}"
                    )
            
            if result.get('quantidade'):
                self.quantidade_input.setValue(int(float(result['quantidade'])))
                filled_fields.append(f"Quantidade: {result['quantidade']}")
                self.logger.info(f"Quantidade extraída: {result['quantidade']}")
            
            if result.get('medida'):
                # Encontra o item correspondente no ComboBox (ignorando case)
                medida = result['medida'].lower()
                for i in range(self.medida_combo.count()):
                    if medida in self.medida_combo.itemText(i).lower():
                        self.medida_combo.setCurrentIndex(i)
                        filled_fields.append(f"Medida: {result['medida']}")
                        self.logger.info(f"Medida extraída: {result['medida']}")
                        break
            
            if result.get('registro'):
                self.registro_input.setText(result['registro'])
                filled_fields.append(f"Registro: {result['registro']}")
                self.logger.info(f"Registro extraído: {result['registro']}")
            
            if result.get('validade'):
                self.validade_input.setText(result['validade'])
                filled_fields.append(f"Validade: {result['validade']}")
                self.logger.info(f"Validade extraída: {result['validade']}")
            
            # Novos campos extraídos
            if result.get('fabricante'):
                filled_fields.append(f"Fabricante: {result['fabricante']}")
                self.logger.info(f"Fabricante extraído: {result['fabricante']}")
            
            if result.get('concentracao'):
                filled_fields.append(f"Concentração: {result['concentracao']}")
                self.logger.info(f"Concentração extraída: {result['concentracao']}")
            
            if result.get('apresentacao'):
                filled_fields.append(f"Apresentação: {result['apresentacao']}")
                self.logger.info(f"Apresentação extraída: {result['apresentacao']}")
            
            # Mostra o texto extraído para debug (opcional)
            if result.get('texto_extraido'):
                self.logger.debug(f"Texto extraído: {result['texto_extraido'][:200]}...")
            
            # Constrói mensagem de resumo
            if filled_fields:
                summary_message = "Campos extraídos com sucesso:\n\n"
                summary_message += "\n".join(f"• {field}" for field in filled_fields)
                summary_message += "\n\nPor favor, revise os dados antes de adicionar o produto."
                
                QMessageBox.information(
                    self, 
                    "OCR Concluído", 
                    summary_message
                )
            else:
                QMessageBox.warning(
                    self,
                    "OCR Concluído",
                    "Nenhum campo foi extraído automaticamente.\n"
                    "Verifique se a imagem tem boa qualidade e contém texto legível."
                )
            
        except Exception as e:
            self.logger.error(f"Erro ao processar resultado OCR: {str(e)}")
            QMessageBox.critical(self, "Erro", f"Erro ao processar resultado: {str(e)}") 