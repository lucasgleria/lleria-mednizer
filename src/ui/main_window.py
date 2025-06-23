"""
Janela Principal
==============

Este módulo contém a janela principal da aplicação.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QLineEdit, QSplitter, QTabWidget, QMessageBox, QDialog, QTableWidgetItem, QHeaderView
)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QKeySequence

from .widgets import (
    StyledButton, StyledTableWidget, SearchWidget, StatusWidget,
    ArduinoMonitorWidget, ArduinoControlWidget
)
from .styles import Styles
from .config_window import ConfigWindow
from .add_product_window import AddProductWindow
from .products_window import ProductsWindow
from src.services.serial_service import SerialService
from src.services.ocr_service import OCRService
from src.services.export_service import ExportService
from src.database.database import get_produtos, get_product_info
from .dialogs import ProductActionDialog
from .product_detail_window import ProductDetailWindow
# from src.services.alert_service import verificar_alertas

class SearchResultsDialog(QDialog):
    """Janela de diálogo para exibir os resultados da busca."""
    def __init__(self, results, parent=None):
        super().__init__(parent)
        self.results = results
        self.setWindowTitle("Resultados da Busca")
        self.setMinimumSize(800, 400)

        layout = QVBoxLayout(self)
        self.table = StyledTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Nome", "Registro"])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        
        layout.addWidget(self.table)
        self.populate_table()
        
        # Conectar duplo-clique
        self.table.itemDoubleClicked.connect(self.on_item_double_clicked)

    def populate_table(self):
        """Preenche a tabela com os resultados."""
        self.table.setRowCount(len(self.results))
        for row, produto in enumerate(self.results):
            self.table.setItem(row, 0, QTableWidgetItem(str(produto['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(produto['nome']))
            self.table.setItem(row, 2, QTableWidgetItem(produto['registro']))

    def on_item_double_clicked(self, item):
        """Abre a janela de detalhes ao dar duplo-clique."""
        try:
            row_index = item.row()
            if row_index < 0: return

            selected_product_summary = self.results[row_index]
            
            # Precisamos buscar os detalhes completos do produto
            produto_completo = get_product_info(selected_product_summary['nome'], selected_product_summary['registro'])
            
            if not produto_completo:
                QMessageBox.warning(self, "Erro", "Não foi possível carregar os detalhes completos do produto.")
                return

            detail_window = ProductDetailWindow(produto_completo, self)
            detail_window.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao abrir detalhes: {e}")

class MainWindow(QMainWindow):
    """Janela principal da aplicação."""
    
    def __init__(self, serial_service: SerialService, ocr_service: OCRService, 
                 export_service: ExportService, parent=None):
        """Inicializa a janela principal."""
        super().__init__(parent)
        self.serial_service = serial_service
        self.ocr_service = ocr_service
        self.export_service = export_service
        
        self.setup_ui()
        self.setup_connections()
        self.setup_timer()
        
    def setup_ui(self):
        """Configura a interface da janela."""
        self.setWindowTitle("Mednizer - Sistema de Gerenciamento de Medicamentos")
        self.setMinimumSize(1200, 800)
        self.setStyleSheet(Styles.get_application_style())
        
        # Configurar atalhos de teclado
        self.setup_shortcuts()
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Barra de título
        title_layout = QHBoxLayout()
        title_label = QLabel("Mednizer")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 24px;
                font-weight: bold;
                color: #1976D2;
                padding: 10px;
            }
        """)
        title_layout.addWidget(title_label)
        title_layout.addStretch()
        
        # Botões de ação
        action_layout = QHBoxLayout()
        
        # Botão para adicionar produto
        add_product_button = QPushButton("➕ Adicionar Produto")
        add_product_button.clicked.connect(self.show_add_product_window)
        action_layout.addWidget(add_product_button)
        
        # Botão para busca avançada
        advanced_search_button = QPushButton("🔍 Busca Avançada")
        advanced_search_button.clicked.connect(self.show_advanced_search)
        action_layout.addWidget(advanced_search_button)
        
        # Botão para produtos
        products_button = QPushButton("📦 Gerenciar Produtos")
        products_button.clicked.connect(self.show_products_window)
        action_layout.addWidget(products_button)
        
        # Botão para configurações
        config_button = QPushButton("⚙️ Configurações")
        config_button.clicked.connect(self.show_config_window)
        action_layout.addWidget(config_button)
        
        # Botão para backup
        backup_button = QPushButton("💾 Backup")
        backup_button.clicked.connect(self.show_backup_window)
        action_layout.addWidget(backup_button)
        
        action_layout.addStretch()
        
        # Botão para logs
        logs_button = QPushButton("📋 Logs")
        logs_button.clicked.connect(self.show_logs_window)
        action_layout.addWidget(logs_button)
        
        layout.addLayout(title_layout)
        layout.addLayout(action_layout)
        
        # Splitter principal
        main_splitter = QSplitter(Qt.Horizontal)
        
        # Painel esquerdo - Controles principais
        left_panel = QWidget()
        left_layout = QVBoxLayout()
        left_layout.setContentsMargins(0, 0, 0, 0)
        
        # Grupo de Controles Principais
        controls_group = QWidget()
        controls_layout = QVBoxLayout()
        
        # Grupo de Busca
        search_group = QWidget()
        search_layout = QVBoxLayout()
        
        search_label = QLabel("Localizar por Nome:")
        search_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Digite o nome do produto...")
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #BDBDBD;
                border-radius: 5px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #2196F3;
            }
        """)
        
        self.search_btn = StyledButton("🔍 Localizar Produto")
        self.search_btn.clicked.connect(self.search_product)
        self.search_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #F57C00;
            }
            QPushButton:pressed {
                background-color: #E65100;
            }
        """)
        
        self.advanced_search_btn = StyledButton("🔍 Busca Avançada")
        self.advanced_search_btn.clicked.connect(self.show_advanced_search)
        self.advanced_search_btn.setStyleSheet("""
            QPushButton {
                background-color: #9C27B0;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #7B1FA2;
            }
            QPushButton:pressed {
                background-color: #4A148C;
            }
        """)
        
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_btn)
        search_layout.addWidget(self.advanced_search_btn)
        search_group.setLayout(search_layout)
        
        controls_layout.addWidget(search_group)
        controls_group.setLayout(controls_layout)
        
        left_layout.addWidget(controls_group)
        left_layout.addStretch()
        
        left_panel.setLayout(left_layout)
        
        # Painel direito - Monitoramento Arduino
        right_panel = QWidget()
        right_layout = QVBoxLayout()
        right_layout.setContentsMargins(0, 0, 0, 0)
        
        # Widget de monitoramento Arduino
        self.arduino_monitor = ArduinoMonitorWidget()
        right_layout.addWidget(self.arduino_monitor)
        
        # Widget de controle Arduino
        self.arduino_control = ArduinoControlWidget()
        self.arduino_control.calibrate_signal.connect(self.calibrate_arduino)
        self.arduino_control.cancel_signal.connect(self.cancel_arduino)
        self.arduino_control.move_signal.connect(self.move_arduino)
        self.arduino_control.set_speed_signal.connect(self.set_arduino_speed)
        self.arduino_control.guardar_produto_signal.connect(self.guardar_produto_arduino)
        self.arduino_control.retirar_produto_signal.connect(self.retirar_produto_arduino)
        right_layout.addWidget(self.arduino_control)
        
        right_panel.setLayout(right_layout)
        
        # Adiciona painéis ao splitter
        main_splitter.addWidget(left_panel)
        main_splitter.addWidget(right_panel)
        main_splitter.setSizes([400, 800])  # Proporção dos painéis
        
        layout.addWidget(main_splitter)
        
        # Barra de status
        self.status_widget = StatusWidget()
        layout.addWidget(self.status_widget)
        
        central_widget.setLayout(layout)
        
    def setup_connections(self):
        """Configura as conexões de sinais."""
        # Conecta o callback de dados do serial service
        self.serial_service.set_data_callback(self.on_arduino_data)
        
        # Conecta o callback de erro do serial service
        self.serial_service.set_error_callback(self.on_arduino_error)
        
    def setup_timer(self):
        """Configura o timer para atualizações."""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_connection_status)
        self.update_timer.timeout.connect(self.check_alerts)
        self.update_timer.start(60000)  # Atualiza a cada 1 minuto
        self.check_alerts()  # Checa alertas ao iniciar
        
    def on_arduino_data(self, data_type: str, data: dict):
        """Callback para dados recebidos do Arduino."""
        try:
            if data_type == 'temperature_humidity':
                self.arduino_monitor.update_temperature_humidity(
                    data.get('temperature'), data.get('humidity')
                )
            elif data_type == 'position':
                self.arduino_monitor.update_position(
                    data.get('x', 0), data.get('y', 0), data.get('z', 0)
                )
            elif data_type == 'velocity':
                self.arduino_monitor.update_velocity(
                    data.get('x', 0), data.get('y', 0), data.get('z', 0)
                )
            elif data_type == 'acceleration':
                self.arduino_monitor.update_acceleration(
                    data.get('x', 0), data.get('y', 0), data.get('z', 0)
                )
        except Exception as e:
            print(f"Erro ao processar dados do Arduino: {str(e)}")
            
    def on_arduino_error(self, error: str):
        """Callback para erros do Arduino."""
        self.status_widget.set_error(f"Erro Arduino: {error}")
        
    def update_connection_status(self):
        """Atualiza o status de conexão."""
        connected = self.serial_service.is_connected()
        self.arduino_monitor.set_connection_status(connected)
        self.arduino_control.enable_controls(connected)
        
        # Atualiza informações na barra de status
        status_info = []
        
        if connected:
            status_info.append("✅ Conectado ao Arduino")
            
            # Adiciona informações de temperatura e umidade se disponíveis
            current_data = self.serial_service.get_current_data()
            if current_data.get('temperature') is not None:
                status_info.append(f"🌡️ {current_data['temperature']:.1f}°C")
            if current_data.get('humidity') is not None:
                status_info.append(f"💧 {current_data['humidity']:.1f}%")
            
            # Adiciona informações de posição se disponíveis
            position = current_data.get('position', {})
            if position.get('x') is not None:
                status_info.append(f"📍 X:{position['x']:.1f} Y:{position['y']:.1f} Z:{position['z']:.1f}")
        else:
            status_info.append("❌ Desconectado do Arduino")
        
        # Adiciona contador de produtos
        try:
            from src.database.database import get_produtos
            total_produtos = len(get_produtos())
            status_info.append(f"📦 {total_produtos} produtos")
        except:
            pass
        
        # Atualiza a barra de status
        status_text = " | ".join(status_info)
        self.status_widget.set_status(status_text)
        
    def show_config_window(self):
        """Mostra a janela de configurações."""
        try:
            config_window = ConfigWindow(self.serial_service, self)
            config_window.config_saved.connect(self.on_config_saved)
            config_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao abrir configurações: {str(e)}")
            
    def on_config_saved(self):
        """Handler para quando as configurações são salvas."""
        self.status_widget.set_status("Configurações salvas com sucesso!")
        
    def show_add_product_window(self):
        """Mostra a janela de adicionar produto."""
        try:
            add_window = AddProductWindow(self.ocr_service, self)
            add_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao abrir janela de adicionar produto: {str(e)}")
            
    def show_products_window(self):
        """Mostra a janela de produtos."""
        try:
            self.products_window = ProductsWindow(self)
            self.products_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao abrir produtos: {str(e)}")
            
    def search_product(self):
        """Busca um produto e exibe os resultados em uma nova janela."""
        search_term = self.search_input.text().strip()
        if not search_term:
            QMessageBox.warning(self, "Busca", "Por favor, digite um termo para buscar.")
            return
        
        try:
            products = get_produtos(nome=search_term)
            
            if not products:
                QMessageBox.information(self, "Busca", f"Nenhum produto encontrado para '{search_term}'.")
                return

            # Exibe os resultados em um diálogo
            dialog = SearchResultsDialog(products, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Erro de Busca", f"Ocorreu um erro ao buscar: {e}")
            
    def show_advanced_search(self):
        """Mostra a janela de busca avançada."""
        try:
            from .search_window import SearchWindow
            search_window = SearchWindow(self)
            search_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao abrir busca avançada: {str(e)}")
            
    def calibrate_arduino(self):
        """Executa calibração do Arduino."""
        try:
            if self.serial_service.calibrate():
                self.status_widget.set_status("Calibração iniciada...")
            else:
                self.status_widget.set_error("Erro na calibração")
        except Exception as e:
            self.status_widget.set_error(f"Erro na calibração: {str(e)}")
            
    def cancel_arduino(self):
        """Cancela operação do Arduino."""
        try:
            if self.serial_service.cancel_operation():
                self.status_widget.set_status("Operação cancelada")
            else:
                self.status_widget.set_error("Erro ao cancelar operação")
        except Exception as e:
            self.status_widget.set_error(f"Erro ao cancelar: {str(e)}")
            
    def move_arduino(self, x: float, y: float, z: float):
        """Move o Arduino para posição específica."""
        try:
            if self.serial_service.move_to_position(x, y, z):
                self.status_widget.set_status(f"Movendo para X:{x} Y:{y} Z:{z}")
            else:
                self.status_widget.set_error("Erro no movimento")
        except Exception as e:
            self.status_widget.set_error(f"Erro no movimento: {str(e)}")
            
    def set_arduino_speed(self, speed: float):
        """Define velocidade do Arduino."""
        try:
            if self.serial_service.set_speed(speed):
                self.status_widget.set_status(f"Velocidade definida: {speed} mm/min")
            else:
                self.status_widget.set_error("Erro ao definir velocidade")
        except Exception as e:
            self.status_widget.set_error(f"Erro ao definir velocidade: {str(e)}")
    
    def guardar_produto_arduino(self, x: float, z: float):
        """Executa comando de guardar produto no Arduino."""
        try:
            # Primeiro, verifica se há um produto na posição
            from src.database.database import get_produto_por_posicao
            produto = get_produto_por_posicao(x, z)
            
            # Usa o diálogo personalizado
            dialog = ProductActionDialog('guardar', produto, (x, z), self)
            
            if dialog.exec_() == ProductActionDialog.Accepted:
                # Executa o comando no Arduino
                if self.serial_service.guardar_produto(x, z):
                    self.status_widget.set_status(f"Comando de guardar enviado para X:{x} Z:{z}")
                    
                    # Se há um produto selecionado, atualiza o banco
                    if produto:
                        from src.database.database import guardar_produto
                        if guardar_produto(produto['id'], x, z):
                            self.status_widget.set_status(f"Produto {produto['nome']} guardado com sucesso!")
                        else:
                            self.status_widget.set_error("Erro ao atualizar banco de dados")
                else:
                    self.status_widget.set_error("Erro ao enviar comando de guardar")
                
        except Exception as e:
            self.status_widget.set_error(f"Erro ao guardar produto: {str(e)}")
    
    def retirar_produto_arduino(self, x: float, z: float):
        """Executa comando de retirar produto no Arduino."""
        try:
            # Verifica se há um produto na posição
            from src.database.database import get_produto_por_posicao
            produto = get_produto_por_posicao(x, z)
            
            if not produto:
                QMessageBox.warning(
                    self,
                    "Produto não encontrado",
                    f"Não há produto registrado na posição X:{x} Z:{z}"
                )
                return
            
            # Usa o diálogo personalizado
            dialog = ProductActionDialog('retirar', produto, (x, z), self)
            
            if dialog.exec_() == ProductActionDialog.Accepted:
                # Executa o comando no Arduino
                if self.serial_service.retirar_produto(x, z):
                    self.status_widget.set_status(f"Comando de retirar enviado para X:{x} Z:{z}")
                    
                    # Atualiza o banco de dados
                    from src.database.database import retirar_produto
                    if retirar_produto(produto['id'], x, z):
                        self.status_widget.set_status(f"Produto {produto['nome']} retirado com sucesso!")
                    else:
                        self.status_widget.set_error("Erro ao atualizar banco de dados")
                else:
                    self.status_widget.set_error("Erro ao enviar comando de retirar")
                
        except Exception as e:
            self.status_widget.set_error(f"Erro ao retirar produto: {str(e)}")
            
    def check_alerts(self):
        """Verifica se há alertas ativos."""
        try:
            # TODO: Implementar verificação de alertas
            # alertas = verificar_alertas()
            # if alertas:
            #     # Mostrar alertas
            #     pass
            pass
        except Exception as e:
            logger.error(f"Erro ao verificar alertas: {e}")
            
    def closeEvent(self, event):
        """Handler para fechamento da janela."""
        try:
            # Confirma se o usuário quer realmente sair
            reply = QMessageBox.question(
                self,
                "Confirmar Saída",
                "Deseja realmente sair do Mednizer?\n\nTodas as conexões serão fechadas.",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                # Para o monitoramento serial
                self.serial_service.stop_monitoring()
                
                # Finaliza os serviços
                self.serial_service.finalize()
                self.ocr_service.finalize()
                
                event.accept()
            else:
                event.ignore()
                
        except Exception as e:
            print(f"Erro ao fechar janela: {str(e)}")
            event.accept()

    def setup_shortcuts(self):
        """Configura atalhos de teclado."""
        from PyQt5.QtWidgets import QShortcut
        
        # Ctrl+N: Novo produto
        new_product_shortcut = QShortcut(QKeySequence("Ctrl+N"), self)
        new_product_shortcut.activated.connect(self.show_add_product_window)
        
        # Ctrl+F: Busca
        search_shortcut = QShortcut(QKeySequence("Ctrl+F"), self)
        search_shortcut.activated.connect(lambda: self.search_input.setFocus())
        
        # Ctrl+Shift+F: Busca avançada
        advanced_search_shortcut = QShortcut(QKeySequence("Ctrl+Shift+F"), self)
        advanced_search_shortcut.activated.connect(self.show_advanced_search)
        
        # Ctrl+P: Produtos
        products_shortcut = QShortcut(QKeySequence("Ctrl+P"), self)
        products_shortcut.activated.connect(self.show_products_window)
        
        # Ctrl+Q: Sair
        quit_shortcut = QShortcut(QKeySequence("Ctrl+Q"), self)
        quit_shortcut.activated.connect(self.close)
        
        # F5: Atualizar
        refresh_shortcut = QShortcut(QKeySequence("F5"), self)
        refresh_shortcut.activated.connect(self.refresh_data)
        
    def refresh_data(self):
        """Atualiza os dados da interface."""
        try:
            # Atualiza status de conexão
            self.update_connection_status()
            # Atualiza contadores se necessário
            self.status_widget.set_status("Dados atualizados")
        except Exception as e:
            self.status_widget.set_error(f"Erro ao atualizar: {str(e)}")
            
    def show_logs_window(self):
        """Mostra a janela de logs."""
        try:
            from .log_window import LogWindow
            self.logs_window = LogWindow(self)
            self.logs_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao abrir janela de logs: {str(e)}")
            
    def show_backup_window(self):
        """Mostra a janela de backup."""
        try:
            from .backup_window import BackupWindow
            self.backup_window = BackupWindow(self)
            self.backup_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao abrir janela de backup: {str(e)}") 