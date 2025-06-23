"""
Janela de Backup
===============

Este módulo contém a janela de gerenciamento de backups.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
    QTableWidget, QTableWidgetItem, QLabel, QLineEdit, QMessageBox,
    QHeaderView, QProgressBar, QGroupBox, QFormLayout, QSpinBox
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

from ..services.backup_service import BackupService
from ..services.audit_service import AuditService
from .styles import Styles

class BackupWindow(QMainWindow):
    """Janela de gerenciamento de backups."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.backup_service = BackupService()
        self.audit_service = AuditService()
        self.setup_ui()
        self.load_backups()
        
    def setup_ui(self):
        """Configura a interface da janela."""
        self.setWindowTitle("Gerenciamento de Backups - Mednizer")
        self.setMinimumSize(800, 600)
        self.setStyleSheet(Styles.get_application_style())
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        layout = QVBoxLayout()
        
        # Título
        title_label = QLabel("Gerenciamento de Backups")
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # Seção de criar backup
        create_group = QGroupBox("Criar Novo Backup")
        create_layout = QFormLayout()
        
        self.description_input = QLineEdit()
        self.description_input.setPlaceholderText("Descrição opcional do backup")
        create_layout.addRow("Descrição:", self.description_input)
        
        create_button = QPushButton("📦 Criar Backup")
        create_button.clicked.connect(self.create_backup)
        create_layout.addRow("", create_button)
        
        create_group.setLayout(create_layout)
        layout.addWidget(create_group)
        
        # Seção de backups existentes
        backups_group = QGroupBox("Backups Existentes")
        backups_layout = QVBoxLayout()
        
        # Tabela de backups
        self.backups_table = QTableWidget()
        self.backups_table.setColumnCount(6)
        self.backups_table.setHorizontalHeaderLabels([
            "Data/Hora", "Descrição", "Tamanho", "Ações", "", ""
        ])
        
        # Configurar tabela
        header = self.backups_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        
        self.backups_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.backups_table.setAlternatingRowColors(True)
        
        backups_layout.addWidget(self.backups_table)
        
        # Botões de ação
        buttons_layout = QHBoxLayout()
        
        refresh_button = QPushButton("🔄 Atualizar")
        refresh_button.clicked.connect(self.load_backups)
        buttons_layout.addWidget(refresh_button)
        
        cleanup_button = QPushButton("🧹 Limpar Antigos")
        cleanup_button.clicked.connect(self.cleanup_old_backups)
        buttons_layout.addWidget(cleanup_button)
        
        buttons_layout.addStretch()
        
        close_button = QPushButton("❌ Fechar")
        close_button.clicked.connect(self.close)
        buttons_layout.addWidget(close_button)
        
        backups_layout.addLayout(buttons_layout)
        backups_group.setLayout(backups_layout)
        layout.addWidget(backups_group)
        
        # Barra de status
        self.status_label = QLabel("Pronto")
        self.status_label.setStyleSheet("color: gray;")
        layout.addWidget(self.status_label)
        
        central_widget.setLayout(layout)
        
    def load_backups(self):
        """Carrega a lista de backups."""
        try:
            backups = self.backup_service.list_backups()
            
            self.backups_table.setRowCount(len(backups))
            
            for row, backup in enumerate(backups):
                # Data/Hora
                created = backup['created']
                date_str = created.strftime("%d/%m/%Y %H:%M:%S")
                self.backups_table.setItem(row, 0, QTableWidgetItem(date_str))
                
                # Descrição
                description = backup.get('description', '')
                self.backups_table.setItem(row, 1, QTableWidgetItem(description))
                
                # Tamanho
                size_mb = backup['size'] / (1024 * 1024)
                size_str = f"{size_mb:.2f} MB"
                self.backups_table.setItem(row, 2, QTableWidgetItem(size_str))
                
                # Botão Restaurar
                restore_button = QPushButton("🔄 Restaurar")
                restore_button.clicked.connect(lambda checked, path=backup['path']: self.restore_backup(path))
                self.backups_table.setCellWidget(row, 3, restore_button)
                
                # Botão Excluir
                delete_button = QPushButton("🗑️ Excluir")
                delete_button.clicked.connect(lambda checked, path=backup['path']: self.delete_backup(path))
                self.backups_table.setCellWidget(row, 4, delete_button)
                
                # Armazena o caminho do backup
                self.backups_table.setItem(row, 5, QTableWidgetItem(backup['path']))
            
            self.status_label.setText(f"Carregados {len(backups)} backups")
            
        except Exception as e:
            self.status_label.setText(f"Erro ao carregar backups: {str(e)}")
            QMessageBox.critical(self, "Erro", f"Erro ao carregar backups: {str(e)}")
    
    def create_backup(self):
        """Cria um novo backup."""
        try:
            description = self.description_input.text().strip()
            
            # Mostra progresso
            self.status_label.setText("Criando backup...")
            
            # Cria o backup
            backup_path = self.backup_service.create_backup(description)
            
            # Registra na auditoria
            self.audit_service.log_backup_action(
                "create", backup_path, description, success=True
            )
            
            # Limpa descrição
            self.description_input.clear()
            
            # Recarrega lista
            self.load_backups()
            
            self.status_label.setText("Backup criado com sucesso!")
            QMessageBox.information(self, "Sucesso", f"Backup criado com sucesso!\nCaminho: {backup_path}")
            
        except Exception as e:
            self.status_label.setText(f"Erro ao criar backup: {str(e)}")
            QMessageBox.critical(self, "Erro", f"Erro ao criar backup: {str(e)}")
            
            # Registra erro na auditoria
            self.audit_service.log_backup_action(
                "create", "", description, success=False
            )
    
    def restore_backup(self, backup_path):
        """Restaura um backup."""
        try:
            reply = QMessageBox.question(
                self,
                "Confirmar Restauração",
                f"Deseja realmente restaurar este backup?\n\n"
                f"Caminho: {backup_path}\n\n"
                f"⚠️ ATENÇÃO: Esta ação irá substituir todos os dados atuais!",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                self.status_label.setText("Restaurando backup...")
                
                # Restaura o backup
                success = self.backup_service.restore_backup(backup_path)
                
                if success:
                    # Registra na auditoria
                    self.audit_service.log_backup_action(
                        "restore", backup_path, "", success=True
                    )
                    
                    self.status_label.setText("Backup restaurado com sucesso!")
                    QMessageBox.information(self, "Sucesso", "Backup restaurado com sucesso!\nA aplicação será reiniciada.")
                    
                    # Fecha a janela
                    self.close()
                else:
                    self.status_label.setText("Erro ao restaurar backup")
                    QMessageBox.critical(self, "Erro", "Erro ao restaurar backup.")
                    
                    # Registra erro na auditoria
                    self.audit_service.log_backup_action(
                        "restore", backup_path, "", success=False
                    )
                    
        except Exception as e:
            self.status_label.setText(f"Erro ao restaurar backup: {str(e)}")
            QMessageBox.critical(self, "Erro", f"Erro ao restaurar backup: {str(e)}")
    
    def delete_backup(self, backup_path):
        """Exclui um backup."""
        try:
            reply = QMessageBox.question(
                self,
                "Confirmar Exclusão",
                f"Deseja realmente excluir este backup?\n\n"
                f"Caminho: {backup_path}\n\n"
                f"Esta ação não pode ser desfeita.",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                # Exclui o backup
                success = self.backup_service.delete_backup(backup_path)
                
                if success:
                    # Registra na auditoria
                    self.audit_service.log_backup_action(
                        "delete", backup_path, "", success=True
                    )
                    
                    # Recarrega lista
                    self.load_backups()
                    
                    self.status_label.setText("Backup excluído com sucesso!")
                    QMessageBox.information(self, "Sucesso", "Backup excluído com sucesso!")
                else:
                    self.status_label.setText("Erro ao excluir backup")
                    QMessageBox.critical(self, "Erro", "Erro ao excluir backup.")
                    
                    # Registra erro na auditoria
                    self.audit_service.log_backup_action(
                        "delete", backup_path, "", success=False
                    )
                    
        except Exception as e:
            self.status_label.setText(f"Erro ao excluir backup: {str(e)}")
            QMessageBox.critical(self, "Erro", f"Erro ao excluir backup: {str(e)}")
    
    def cleanup_old_backups(self):
        """Remove backups antigos."""
        try:
            reply = QMessageBox.question(
                self,
                "Limpar Backups Antigos",
                "Deseja remover backups antigos, mantendo apenas os 10 mais recentes?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                self.status_label.setText("Removendo backups antigos...")
                
                # Remove backups antigos
                removed_count = self.backup_service.cleanup_old_backups(10)
                
                # Recarrega lista
                self.load_backups()
                
                self.status_label.setText(f"Removidos {removed_count} backups antigos")
                QMessageBox.information(self, "Sucesso", f"Removidos {removed_count} backups antigos!")
                
        except Exception as e:
            self.status_label.setText(f"Erro ao limpar backups: {str(e)}")
            QMessageBox.critical(self, "Erro", f"Erro ao limpar backups: {str(e)}") 