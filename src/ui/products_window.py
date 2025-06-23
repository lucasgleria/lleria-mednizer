"""
Janela de Produtos
=================

Este módulo contém a janela para exibir produtos existentes.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QTableWidget, QTableWidgetItem, QMessageBox,
    QHeaderView, QMenu, QAction, QLineEdit, QComboBox, QFileDialog
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

from .widgets import StyledButton, StyledTableWidget
# Remover importação do Styles para evitar problemas
# from .styles import Styles
from src.database.database import get_produtos, remover_produto
from src.services.export_service import ExportService
from .product_detail_window import ProductDetailWindow

class ProductsWindow(QMainWindow):
    """Janela para exibir produtos existentes."""
    
    # Sinais
    product_updated = pyqtSignal()
    
    def __init__(self, parent=None):
        """Inicializa a janela."""
        super().__init__(parent)
        self.export_service = ExportService()
        self.filtered_produtos = []
        self.setup_ui()
        self.load_products()
        
    def setup_ui(self):
        """Configura a interface da janela."""
        self.setWindowTitle("Produtos Existentes - Mednizer")
        self.setMinimumSize(1000, 600)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f0f0;
            }
            QWidget {
                background-color: white;
            }
            QLabel {
                font-size: 12px;
                font-weight: bold;
                color: #1976D2;
                padding: 10px;
            }
            QPushButton {
                background-color: #1976D2;
                color: white;
                border: none;
                border-radius: 3px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #1565C0;
            }
            QTableWidget {
                background-color: white;
            }
            QHeaderView::section {
                background-color: #1976D2;
                color: white;
            }
            QHeaderView::section:checked {
                background-color: #1565C0;
            }
        """)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Título
        title_label = QLabel("Produtos Existentes")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;
                color: #1976D2;
                padding: 10px;
            }
        """)
        layout.addWidget(title_label)
        
        # Barra de ferramentas
        toolbar_layout = QHBoxLayout()
        
        self.refresh_btn = StyledButton("🔄 Atualizar")
        self.refresh_btn.clicked.connect(self.load_products)
        toolbar_layout.addWidget(self.refresh_btn)
        
        self.export_btn = StyledButton("📊 Exportar")
        self.export_btn.clicked.connect(self.export_products)
        toolbar_layout.addWidget(self.export_btn)
        
        toolbar_layout.addStretch()
        
        # Contador de produtos
        self.count_label = QLabel("0 produtos encontrados")
        self.count_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                color: #666;
                padding: 5px;
            }
        """)
        toolbar_layout.addWidget(self.count_label)
        
        layout.addLayout(toolbar_layout)
        
        # Filtros
        filters_layout = QHBoxLayout()
        
        # Filtro por nome
        filters_layout.addWidget(QLabel("Nome:"))
        self.name_filter = QLineEdit()
        self.name_filter.setPlaceholderText("Filtrar por nome...")
        self.name_filter.textChanged.connect(self.apply_filters)
        filters_layout.addWidget(self.name_filter)
        
        # Filtro por registro
        filters_layout.addWidget(QLabel("Registro:"))
        self.registro_filter = QLineEdit()
        self.registro_filter.setPlaceholderText("Filtrar por registro...")
        self.registro_filter.textChanged.connect(self.apply_filters)
        filters_layout.addWidget(self.registro_filter)
        
        # Filtro por status
        filters_layout.addWidget(QLabel("Status:"))
        self.status_filter = QComboBox()
        self.status_filter.addItems(["Todos", "Disponível", "Guardado", "Retirado"])
        self.status_filter.currentTextChanged.connect(self.apply_filters)
        filters_layout.addWidget(self.status_filter)
        
        # Botão para limpar filtros
        self.clear_filters_btn = StyledButton("🗑️ Limpar Filtros")
        self.clear_filters_btn.clicked.connect(self.clear_filters)
        filters_layout.addWidget(self.clear_filters_btn)
        
        filters_layout.addStretch()
        
        layout.addLayout(filters_layout)
        
        # Tabela de produtos
        self.products_table = StyledTableWidget()
        self.products_table.setColumnCount(7)
        self.products_table.setHorizontalHeaderLabels([
            "ID", "Nome", "Registro", "Validade", "Eixo X", "Eixo Z", "Quantidade"
        ])
        
        # Aumenta a altura da linha para um melhor espaçamento
        self.products_table.verticalHeader().setDefaultSectionSize(35)
        
        # Configurar cabeçalhos
        header = self.products_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # ID
        header.setSectionResizeMode(1, QHeaderView.Stretch)  # Nome
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)  # Registro
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)  # Validade
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)  # Eixo X
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)  # Eixo Z
        header.setSectionResizeMode(6, QHeaderView.ResizeToContents)  # Quantidade
        
        # Configurar menu de contexto
        self.products_table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.products_table.customContextMenuRequested.connect(self.show_context_menu)
        
        # Conectar o duplo-clique para abrir detalhes
        self.products_table.itemDoubleClicked.connect(self.open_product_details)
        
        layout.addWidget(self.products_table)
        
        central_widget.setLayout(layout)
        
    def load_products(self):
        """Carrega os produtos do banco de dados."""
        try:
            produtos = get_produtos()
            self.filtered_produtos = produtos
            self.products_table.setRowCount(len(produtos))
            
            for row, produto in enumerate(produtos):
                # ID
                self.products_table.setItem(row, 0, QTableWidgetItem(str(produto['id'])))
                
                # Nome
                self.products_table.setItem(row, 1, QTableWidgetItem(produto['nome']))
                
                # Registro
                self.products_table.setItem(row, 2, QTableWidgetItem(produto['registro']))
                
                # Validade
                self.products_table.setItem(row, 3, QTableWidgetItem(produto['validade']))
                
                # Eixo X
                self.products_table.setItem(row, 4, QTableWidgetItem(f"{produto['eixo_x']} mm"))
                
                # Eixo Z
                self.products_table.setItem(row, 5, QTableWidgetItem(f"{produto['eixo_z']} mm"))
                
                # Quantidade
                quantidade_text = f"{produto['quantidade']} {produto['medida']}"
                self.products_table.setItem(row, 6, QTableWidgetItem(quantidade_text))
            
            # Atualizar contador
            self.count_label.setText(f"{len(produtos)} produtos encontrados")
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao carregar produtos: {str(e)}")
    
    def show_context_menu(self, position):
        """Mostra menu de contexto na tabela."""
        try:
            # Pega o índice e o item da tabela na posição do clique
            index = self.products_table.indexAt(position)
            if not index.isValid():
                return
            
            row = index.row()
            produto = self.filtered_produtos[row]
            
            # Cria o menu de contexto
            context_menu = QMenu(self)
            
            # Ações do menu
            view_action = QAction("👁️ Ver Detalhes", self)
            edit_action = QAction("✏️ Editar", self)
            delete_action = QAction("🗑️ Excluir", self)
            guard_action = QAction("📦 Guardar Produto", self)
            retire_action = QAction("📤 Retirar Produto", self)
            
            # Conecta as ações aos métodos
            view_action.triggered.connect(lambda: self.show_product_details(produto))
            edit_action.triggered.connect(lambda: self.edit_product(produto))
            delete_action.triggered.connect(lambda: self.delete_product(produto))
            guard_action.triggered.connect(lambda: self.guard_product(produto))
            retire_action.triggered.connect(lambda: self.retire_product(produto))

            # Adiciona ações ao menu
            context_menu.addAction(view_action)
            context_menu.addSeparator()
            context_menu.addAction(edit_action)
            context_menu.addAction(delete_action)
            context_menu.addSeparator()
            context_menu.addAction(guard_action)
            context_menu.addAction(retire_action)
            
            # Mostra o menu na posição global do cursor
            context_menu.exec_(self.products_table.viewport().mapToGlobal(position))
            
        except IndexError:
            # Ignora cliques em áreas vazias da tabela
            pass
        except Exception as e:
            QMessageBox.critical(self, "Erro de Menu", f"Não foi possível exibir o menu de ações: {e}")
    
    def show_product_details(self, produto):
        """Mostra detalhes do produto em uma janela."""
        from PyQt5.QtWidgets import QDialog, QVBoxLayout, QGridLayout, QLabel, QPushButton
        
        dialog = QDialog(self)
        dialog.setWindowTitle(f"Detalhes do Produto - {produto['nome']}")
        dialog.setModal(True)
        dialog.setMinimumSize(400, 300)
        
        layout = QVBoxLayout()
        
        # Informações do produto
        info_layout = QGridLayout()
        info_layout.addWidget(QLabel("Nome:"), 0, 0)
        info_layout.addWidget(QLabel(produto['nome']), 0, 1)
        
        info_layout.addWidget(QLabel("Registro:"), 1, 0)
        info_layout.addWidget(QLabel(produto['registro']), 1, 1)
        
        info_layout.addWidget(QLabel("Validade:"), 2, 0)
        info_layout.addWidget(QLabel(produto['validade']), 2, 1)
        
        info_layout.addWidget(QLabel("Posição X:"), 3, 0)
        info_layout.addWidget(QLabel(f"{produto['eixo_x']} mm"), 3, 1)
        
        info_layout.addWidget(QLabel("Posição Z:"), 4, 0)
        info_layout.addWidget(QLabel(f"{produto['eixo_z']} mm"), 4, 1)
        
        info_layout.addWidget(QLabel("Quantidade:"), 5, 0)
        quantidade_text = f"{produto['quantidade']} {produto['medida']}"
        info_layout.addWidget(QLabel(quantidade_text), 5, 1)
        
        info_layout.addWidget(QLabel("Status:"), 6, 0)
        status = self.get_product_status(produto)
        info_layout.addWidget(QLabel(status), 6, 1)
        
        layout.addLayout(info_layout)
        
        # Botões
        button_layout = QHBoxLayout()
        close_btn = QPushButton("Fechar")
        close_btn.clicked.connect(dialog.accept)
        button_layout.addStretch()
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        dialog.setLayout(layout)
        dialog.exec_()
    
    def guard_product(self, produto):
        """Guarda o produto."""
        reply = QMessageBox.question(
            self,
            "Confirmar Guarda",
            f"Deseja guardar o produto '{produto['nome']}' na posição X:{produto['eixo_x']} Z:{produto['eixo_z']}?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            from src.database.database import guardar_produto
            if guardar_produto(produto['id'], produto['eixo_x'], produto['eixo_z']):
                QMessageBox.information(self, "Sucesso", f"Produto '{produto['nome']}' guardado com sucesso!")
                self.load_products()  # Recarrega a lista
            else:
                QMessageBox.critical(self, "Erro", "Erro ao guardar produto.")
    
    def retire_product(self, produto):
        """Retira o produto."""
        reply = QMessageBox.question(
            self,
            "Confirmar Retirada",
            f"Deseja retirar o produto '{produto['nome']}' da posição X:{produto['eixo_x']} Z:{produto['eixo_z']}?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            from src.database.database import retirar_produto
            if retirar_produto(produto['id'], produto['eixo_x'], produto['eixo_z']):
                QMessageBox.information(self, "Sucesso", f"Produto '{produto['nome']}' retirado com sucesso!")
                self.load_products()  # Recarrega a lista
            else:
                QMessageBox.critical(self, "Erro", "Erro ao retirar produto.")
    
    def edit_product(self, produto):
        """Edita um produto."""
        # TODO: Implementar edição de produto
        QMessageBox.information(self, "Editar Produto", 
                              f"Editar produto: {produto['nome']}\n\nFuncionalidade em desenvolvimento.")
    
    def delete_product(self, produto):
        """Exclui um produto."""
        reply = QMessageBox.question(
            self,
            "Confirmar Exclusão",
            f"Deseja realmente excluir o produto '{produto['nome']}'?\n\nEsta ação não pode ser desfeita.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                if remover_produto(produto['id']):
                    QMessageBox.information(self, "Sucesso", f"Produto '{produto['nome']}' excluído com sucesso!")
                    self.load_products()  # Recarrega a lista
                else:
                    QMessageBox.critical(self, "Erro", "Erro ao excluir produto.")
            except Exception as e:
                QMessageBox.critical(self, "Erro", f"Erro ao excluir produto: {str(e)}")
    
    def export_products(self):
        """Exporta os produtos filtrados/visíveis."""
        if not self.filtered_produtos:
            QMessageBox.warning(self, "Aviso", "Nenhum produto para exportar.")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Exportar Produtos", "", "CSV (*.csv);;JSON (*.json);;Excel (*.xlsx)")
        if not path:
            return
        ext = path.split('.')[-1].lower()
        if ext not in ["csv", "json", "xlsx"]:
            QMessageBox.warning(self, "Aviso", "Escolha um formato válido: CSV, JSON ou Excel.")
            return
        if self.export_service.export_results(self.filtered_produtos, path):
            QMessageBox.information(self, "Exportação", f"Produtos exportados com sucesso para {path}")
        else:
            QMessageBox.critical(self, "Erro", "Erro ao exportar produtos.")
    
    def closeEvent(self, event):
        """Evento chamado quando a janela é fechada."""
        event.accept()
    
    def apply_filters(self):
        """Aplica filtros na tabela."""
        try:
            all_produtos = get_produtos()
            filtered_produtos = []
            name_filter = self.name_filter.text().lower()
            registro_filter = self.registro_filter.text().lower()
            status_filter = self.status_filter.currentText()
            for produto in all_produtos:
                if name_filter and name_filter not in produto['nome'].lower():
                    continue
                if registro_filter and registro_filter not in produto['registro'].lower():
                    continue
                if status_filter != "Todos":
                    produto_status = self.get_product_status(produto)
                    if status_filter != produto_status:
                        continue
                filtered_produtos.append(produto)
            self.filtered_produtos = filtered_produtos
            self.products_table.setRowCount(len(filtered_produtos))
            for row, produto in enumerate(filtered_produtos):
                self.products_table.setItem(row, 0, QTableWidgetItem(str(produto['id'])))
                self.products_table.setItem(row, 1, QTableWidgetItem(produto['nome']))
                self.products_table.setItem(row, 2, QTableWidgetItem(produto['registro']))
                self.products_table.setItem(row, 3, QTableWidgetItem(produto['validade']))
                self.products_table.setItem(row, 4, QTableWidgetItem(f"{produto['eixo_x']} mm"))
                self.products_table.setItem(row, 5, QTableWidgetItem(f"{produto['eixo_z']} mm"))
                quantidade_text = f"{produto['quantidade']} {produto['medida']}"
                self.products_table.setItem(row, 6, QTableWidgetItem(quantidade_text))
            self.count_label.setText(f"{len(filtered_produtos)} produtos encontrados")
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao aplicar filtros: {str(e)}")
    
    def clear_filters(self):
        """Limpa todos os filtros."""
        self.name_filter.clear()
        self.registro_filter.clear()
        self.status_filter.setCurrentText("Todos")
        self.load_products()
    
    def get_product_status(self, produto: dict) -> str:
        """Determina o status de um produto."""
        if produto.get('data_retirada'):
            return "Retirado"
        elif produto.get('data_guardada'):
            return "Guardado"
        else:
            return "Disponível"
    
    def open_product_details(self, item):
        """Abre a janela de detalhes para o item clicado."""
        try:
            row = item.row()
            if row < 0 or row >= len(self.filtered_produtos):
                return
            
            produto = self.filtered_produtos[row]
            
            # Cria e exibe a janela de detalhes
            detail_window = ProductDetailWindow(produto, self)
            
            # Conecta os sinais da janela de detalhes aos métodos desta janela
            detail_window.edit_requested.connect(self.edit_product)
            detail_window.delete_requested.connect(self.delete_product)
            detail_window.guard_requested.connect(self.guard_product)
            detail_window.retire_requested.connect(self.retire_product)
            
            # Executa a janela de forma modal e atualiza a lista depois
            if detail_window.exec_():
                self.load_products()

        except IndexError:
            # Evita erro se o clique for em uma área inválida
            pass
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Não foi possível abrir os detalhes do produto: {e}") 