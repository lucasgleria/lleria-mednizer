"""
Diálogo de Escolha de Medicamento
================================

Este módulo contém o diálogo para escolher entre múltiplos nomes
de medicamentos encontrados pelo OCR.
"""

from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QListWidget, 
    QPushButton, QListWidgetItem, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from ..styles import Styles

class MedicineChoiceDialog(QDialog):
    """Diálogo para escolher entre múltiplos nomes de medicamentos."""
    
    def __init__(self, medicine_names: list, parent=None):
        """
        Inicializa o diálogo.
        
        Args:
            medicine_names (list): Lista de nomes de medicamentos encontrados
            parent: Widget pai
        """
        super().__init__(parent)
        self.medicine_names = medicine_names
        self.selected_medicine = None
        self.setup_ui()
        
    def setup_ui(self):
        """Configura a interface do diálogo."""
        self.setWindowTitle("Escolha o Nome Correto")
        self.setMinimumSize(400, 300)
        self.setStyleSheet(Styles.get_application_style())
        
        # Layout principal
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Título
        title_label = QLabel("Múltiplos medicamentos encontrados.\nEscolha o nome correto:")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 14px;
                font-weight: bold;
                color: #1976D2;
                padding: 10px;
            }
        """)
        layout.addWidget(title_label)
        
        # Lista de medicamentos
        self.medicine_list = QListWidget()
        self.medicine_list.setStyleSheet("""
            QListWidget {
                border: 2px solid #BDBDBD;
                border-radius: 5px;
                padding: 5px;
                font-size: 12px;
                background-color: white;
            }
            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #E0E0E0;
            }
            QListWidget::item:selected {
                background-color: #2196F3;
                color: white;
            }
            QListWidget::item:hover {
                background-color: #E3F2FD;
            }
        """)
        
        # Adiciona os nomes à lista
        for medicine in self.medicine_names:
            item = QListWidgetItem(medicine)
            self.medicine_list.addItem(item)
        
        # Seleciona o primeiro item por padrão
        if self.medicine_list.count() > 0:
            self.medicine_list.setCurrentRow(0)
        
        layout.addWidget(self.medicine_list)
        
        # Botões
        button_layout = QHBoxLayout()
        
        self.cancel_btn = QPushButton("Cancelar")
        self.cancel_btn.clicked.connect(self.reject)
        self.cancel_btn.setStyleSheet("""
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
        
        self.confirm_btn = QPushButton("Confirmar")
        self.confirm_btn.clicked.connect(self.accept_selection)
        self.confirm_btn.setStyleSheet("""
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
        
        button_layout.addWidget(self.cancel_btn)
        button_layout.addStretch()
        button_layout.addWidget(self.confirm_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Conecta duplo-clique para confirmar
        self.medicine_list.itemDoubleClicked.connect(self.accept_selection)
        
    def accept_selection(self):
        """Confirma a seleção do usuário."""
        current_item = self.medicine_list.currentItem()
        if current_item:
            self.selected_medicine = current_item.text()
            self.accept()
        else:
            QMessageBox.warning(self, "Seleção", "Por favor, selecione um medicamento.")
    
    def get_selected_medicine(self) -> str:
        """Retorna o medicamento selecionado."""
        return self.selected_medicine 