"""
Janela de Busca Avançada
========================

Este módulo contém a janela para busca avançada de produtos.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QLineEdit, QComboBox, QTableWidget, QTableWidgetItem,
    QGroupBox, QGridLayout, QSpinBox, QDoubleSpinBox,
    QHeaderView, QMessageBox, QTabWidget, QFileDialog
)
from PyQt5.QtCore import Qt
from src.services.export_service import ExportService
from src.database.database import (
    get_produtos, localizar_produto, get_produtos_guardados, 
    get_produtos_retirados, get_products_by_validity, get_product_info
)
from .product_detail_window import ProductDetailWindow

class SearchWindow(QMainWindow):
    """Janela de busca avançada de produtos."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.export_service = ExportService()
        self.setup_ui()
        self.setup_connections()
        self.current_results = []
        
    def setup_ui(self):
        self.setWindowTitle("Busca Avançada - Mednizer")
        self.setMinimumSize(1000, 700)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(15)
        
        title_label = QLabel("Busca Avançada de Produtos")
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #1976D2; padding: 10px;")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        self.tab_widget = QTabWidget()
        self.setup_text_search_tab()
        self.setup_advanced_filters_tab()
        self.setup_status_tab()
        layout.addWidget(self.tab_widget)
        
        button_layout = QHBoxLayout()
        self.export_btn = QPushButton("📊 Exportar Resultados")
        self.export_btn.setEnabled(False)
        self.export_btn.clicked.connect(self.export_results)
        self.clear_btn = QPushButton("🗑️ Limpar Busca")
        self.clear_btn.clicked.connect(self.clear_search)
        button_layout.addStretch()
        button_layout.addWidget(self.clear_btn)
        button_layout.addWidget(self.export_btn)
        layout.addLayout(button_layout)
        central_widget.setLayout(layout)
    
    def setup_text_search_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        search_group = QGroupBox("Busca por Texto")
        search_layout = QGridLayout()
        search_layout.addWidget(QLabel("Termo de Busca:"), 0, 0)
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Digite nome, registro ou medida...")
        search_layout.addWidget(self.search_input, 0, 1)
        search_layout.addWidget(QLabel("Tipo:"), 1, 0)
        self.search_type = QComboBox()
        self.search_type.addItems(["Todos os campos", "Nome", "Registro", "Medida"])
        search_layout.addWidget(self.search_type, 1, 1)
        self.search_btn = QPushButton("🔍 Buscar")
        self.search_btn.clicked.connect(self.perform_text_search)
        search_layout.addWidget(self.search_btn, 2, 0, 1, 2)
        search_group.setLayout(search_layout)
        layout.addWidget(search_group)
        self.text_results_table = QTableWidget()
        self.text_results_table.setColumnCount(8)
        self.text_results_table.setHorizontalHeaderLabels([
            "ID", "Nome", "Registro", "Validade", "Posição X", "Posição Z", "Quantidade", "Status"
        ])
        header = self.text_results_table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.text_results_table.itemDoubleClicked.connect(self.open_product_details)
        layout.addWidget(self.text_results_table)
        tab.setLayout(layout)
        self.tab_widget.addTab(tab, "Busca por Texto")
    
    def setup_advanced_filters_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        filters_group = QGroupBox("Filtros Avançados")
        filters_layout = QGridLayout()
        filters_layout.addWidget(QLabel("Validade (próximos dias):"), 0, 0)
        self.validity_days = QSpinBox()
        self.validity_days.setRange(1, 365)
        self.validity_days.setValue(30)
        self.validity_days.setSuffix(" dias")
        filters_layout.addWidget(self.validity_days, 0, 1)
        filters_layout.addWidget(QLabel("Temperatura mínima:"), 1, 0)
        self.temp_min = QDoubleSpinBox()
        self.temp_min.setRange(-50, 100)
        self.temp_min.setSuffix(" °C")
        filters_layout.addWidget(self.temp_min, 1, 1)
        filters_layout.addWidget(QLabel("Umidade mínima:"), 2, 0)
        self.humidity_min = QDoubleSpinBox()
        self.humidity_min.setRange(0, 100)
        self.humidity_min.setSuffix(" %")
        filters_layout.addWidget(self.humidity_min, 2, 1)
        filters_layout.addWidget(QLabel("Posição X:"), 3, 0)
        self.pos_x_filter = QDoubleSpinBox()
        self.pos_x_filter.setRange(-1000, 1000)
        self.pos_x_filter.setSuffix(" mm")
        filters_layout.addWidget(self.pos_x_filter, 3, 1)
        filters_layout.addWidget(QLabel("Posição Z:"), 4, 0)
        self.pos_z_filter = QDoubleSpinBox()
        self.pos_z_filter.setRange(-1000, 1000)
        self.pos_z_filter.setSuffix(" mm")
        filters_layout.addWidget(self.pos_z_filter, 4, 1)
        self.apply_filters_btn = QPushButton("🔍 Aplicar Filtros")
        self.apply_filters_btn.clicked.connect(self.apply_advanced_filters)
        filters_layout.addWidget(self.apply_filters_btn, 5, 0, 1, 2)
        filters_group.setLayout(filters_layout)
        layout.addWidget(filters_group)
        self.filters_results_table = QTableWidget()
        self.filters_results_table.setColumnCount(8)
        self.filters_results_table.setHorizontalHeaderLabels([
            "ID", "Nome", "Registro", "Validade", "Posição X", "Posição Z", "Quantidade", "Status"
        ])
        header = self.filters_results_table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.filters_results_table.itemDoubleClicked.connect(self.open_product_details)
        layout.addWidget(self.filters_results_table)
        tab.setLayout(layout)
        self.tab_widget.addTab(tab, "Filtros Avançados")
    
    def setup_status_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        status_buttons_layout = QHBoxLayout()
        self.guarded_btn = QPushButton("📦 Produtos Guardados")
        self.guarded_btn.clicked.connect(self.show_guarded_products)
        self.retired_btn = QPushButton("📤 Produtos Retirados")
        self.retired_btn.clicked.connect(self.show_retired_products)
        self.expiring_btn = QPushButton("⚠️ Produtos Vencendo")
        self.expiring_btn.clicked.connect(self.show_expiring_products)
        status_buttons_layout.addWidget(self.guarded_btn)
        status_buttons_layout.addWidget(self.retired_btn)
        status_buttons_layout.addWidget(self.expiring_btn)
        status_buttons_layout.addStretch()
        layout.addLayout(status_buttons_layout)
        self.status_results_table = QTableWidget()
        self.status_results_table.setColumnCount(9)
        self.status_results_table.setHorizontalHeaderLabels([
            "ID", "Nome", "Registro", "Validade", "Posição X", "Posição Z", "Quantidade", "Data Guarda", "Data Retirada"
        ])
        header = self.status_results_table.horizontalHeader()
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.status_results_table.itemDoubleClicked.connect(self.open_product_details)
        layout.addWidget(self.status_results_table)
        tab.setLayout(layout)
        self.tab_widget.addTab(tab, "Status dos Produtos")
    
    def setup_connections(self):
        self.search_input.returnPressed.connect(self.perform_text_search)
    
    def perform_text_search(self):
        search_term = self.search_input.text().strip()
        if not search_term:
            QMessageBox.warning(self, "Aviso", "Digite um termo para buscar.")
            return
        if self.search_type.currentText() == "Todos os campos":
            results = localizar_produto(search_term)
        else:
            field_map = {"Nome": "nome", "Registro": "registro", "Medida": "medida"}
            field = field_map.get(self.search_type.currentText(), "nome")
            results = get_produtos(**{field: search_term})
        self.display_results(self.text_results_table, results)
    
    def apply_advanced_filters(self):
        filters = {}
        validity_days = self.validity_days.value()
        if validity_days > 0:
            from datetime import datetime, timedelta
            limit_date = (datetime.now() + timedelta(days=validity_days)).strftime("%d/%m/%Y")
            filters['validade'] = limit_date
        temp_min = self.temp_min.value()
        if temp_min > -50:
            filters['temperatura'] = temp_min
        humidity_min = self.humidity_min.value()
        if humidity_min > 0:
            filters['umidade'] = humidity_min
        results = get_produtos(**filters)
        pos_x = self.pos_x_filter.value()
        pos_z = self.pos_z_filter.value()
        if pos_x != 0 or pos_z != 0:
            filtered_results = []
            for produto in results:
                if (pos_x == 0 or produto.get('eixo_x') == pos_x) and (pos_z == 0 or produto.get('eixo_z') == pos_z):
                    filtered_results.append(produto)
            results = filtered_results
        self.display_results(self.filters_results_table, results)
    
    def show_guarded_products(self):
        results = get_produtos_guardados()
        self.display_status_results(results, "Produtos Guardados")
    
    def show_retired_products(self):
        results = get_produtos_retirados()
        self.display_status_results(results, "Produtos Retirados")
    
    def show_expiring_products(self):
        validity_days = self.validity_days.value()
        results = get_products_by_validity(validity_days)
        self.display_status_results(results, f"Produtos Vencendo (próximos {validity_days} dias)")
    
    def display_results(self, table: QTableWidget, results: list):
        table.setRowCount(len(results))
        self.current_results = results
        for row, produto in enumerate(results):
            table.setItem(row, 0, QTableWidgetItem(str(produto.get('id', ''))))
            table.setItem(row, 1, QTableWidgetItem(produto.get('nome', '')))
            table.setItem(row, 2, QTableWidgetItem(produto.get('registro', '')))
            table.setItem(row, 3, QTableWidgetItem(produto.get('validade', '')))
            pos_x = produto.get('eixo_x', 0)
            table.setItem(row, 4, QTableWidgetItem(f"{pos_x} mm" if pos_x else ''))
            pos_z = produto.get('eixo_z', 0)
            table.setItem(row, 5, QTableWidgetItem(f"{pos_z} mm" if pos_z else ''))
            quantidade = produto.get('quantidade', 0)
            medida = produto.get('medida', '')
            quantidade_text = f"{quantidade} {medida}" if medida else str(quantidade)
            table.setItem(row, 6, QTableWidgetItem(quantidade_text))
            status = self.get_product_status(produto)
            table.setItem(row, 7, QTableWidgetItem(status))
        self.export_btn.setEnabled(len(results) > 0)
    
    def display_status_results(self, results: list, title: str):
        self.status_results_table.setRowCount(len(results))
        self.current_results = results
        for row, produto in enumerate(results):
            self.status_results_table.setItem(row, 0, QTableWidgetItem(str(produto.get('id', ''))))
            self.status_results_table.setItem(row, 1, QTableWidgetItem(produto.get('nome', '')))
            self.status_results_table.setItem(row, 2, QTableWidgetItem(produto.get('registro', '')))
            self.status_results_table.setItem(row, 3, QTableWidgetItem(produto.get('validade', '')))
            pos_x = produto.get('eixo_x', 0)
            self.status_results_table.setItem(row, 4, QTableWidgetItem(f"{pos_x} mm" if pos_x else ''))
            pos_z = produto.get('eixo_z', 0)
            self.status_results_table.setItem(row, 5, QTableWidgetItem(f"{pos_z} mm" if pos_z else ''))
            quantidade = produto.get('quantidade', 0)
            medida = produto.get('medida', '')
            quantidade_text = f"{quantidade} {medida}" if medida else str(quantidade)
            self.status_results_table.setItem(row, 6, QTableWidgetItem(quantidade_text))
            self.status_results_table.setItem(row, 7, QTableWidgetItem(produto.get('data_guardada', '')))
            self.status_results_table.setItem(row, 8, QTableWidgetItem(produto.get('data_retirada', '')))
        self.export_btn.setEnabled(len(results) > 0)
        self.tab_widget.setCurrentIndex(2)
    
    def get_product_status(self, produto: dict) -> str:
        if produto.get('data_retirada'):
            return "Retirado"
        elif produto.get('data_guardada'):
            return "Guardado"
        else:
            return "Disponível"
    
    def clear_search(self):
        self.search_input.clear()
        self.text_results_table.setRowCount(0)
        self.filters_results_table.setRowCount(0)
        self.status_results_table.setRowCount(0)
        self.export_btn.setEnabled(False)
    
    def export_results(self):
        if not self.current_results:
            QMessageBox.warning(self, "Aviso", "Nenhum resultado para exportar.")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Exportar Resultados", "", "CSV (*.csv);;JSON (*.json);;Excel (*.xlsx)")
        if not path:
            return
        ext = path.split('.')[-1].lower()
        if ext not in ["csv", "json", "xlsx"]:
            QMessageBox.warning(self, "Aviso", "Escolha um formato válido: CSV, JSON ou Excel.")
            return
        if self.export_service.export_results(self.current_results, path):
            QMessageBox.information(self, "Exportação", f"Resultados exportados com sucesso para {path}")
        else:
            QMessageBox.critical(self, "Erro", "Erro ao exportar resultados.")
    
    def open_product_details(self, item):
        """Abre a janela de detalhes para o item com duplo-clique."""
        try:
            # Identifica a tabela ativa
            active_table = self.tab_widget.currentWidget().findChild(QTableWidget)
            if not active_table:
                return

            row = item.row()
            product_id = int(active_table.item(row, 0).text())

            # Encontra o produto na lista de resultados atual
            produto_summary = next((p for p in self.current_results if p['id'] == product_id), None)
            
            if not produto_summary:
                QMessageBox.warning(self, "Erro", "Não foi possível encontrar os dados do produto selecionado.")
                return

            # Busca os detalhes completos
            produto_completo = get_product_info(produto_summary.get('nome'), produto_summary.get('registro'))

            if produto_completo:
                detail_window = ProductDetailWindow(produto_completo, self)
                detail_window.exec_()
            else:
                QMessageBox.warning(self, "Erro", "Não foi possível carregar os detalhes completos do produto.")

        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Ocorreu um erro ao abrir os detalhes: {e}") 