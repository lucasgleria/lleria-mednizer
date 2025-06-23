"""
Tabela Estilizada
==============

Este módulo contém a classe da tabela estilizada.
"""

from PyQt5.QtWidgets import QTableWidget, QHeaderView
from PyQt5.QtCore import Qt

class StyledTableWidget(QTableWidget):
    """Tabela estilizada."""
    
    def __init__(self, parent=None):
        """Inicializa a tabela."""
        super().__init__(parent)
        
        # Configura a tabela
        self.setAlternatingRowColors(True)
        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.setSelectionMode(QTableWidget.SingleSelection)
        self.setEditTriggers(QTableWidget.NoEditTriggers)
        self.setSortingEnabled(True)
        self.setShowGrid(True)
        self.setGridStyle(Qt.SolidLine)
        
        # Configura o cabeçalho
        self.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.horizontalHeader().setHighlightSections(False)
        self.verticalHeader().setVisible(False)
        
        # Define o estilo
        self.setStyleSheet("""
            QTableWidget {
                background-color: white;
                alternate-background-color: #F5F5F5;
                border: 1px solid #BDBDBD;
                border-radius: 4px;
                gridline-color: #E0E0E0;
            }
            QTableWidget::item {
                padding: 5px;
                border-bottom: 1px solid #E0E0E0;
            }
            QTableWidget::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
            }
            QHeaderView::section {
                background-color: #F5F5F5;
                color: #424242;
                padding: 5px;
                border: none;
                border-bottom: 1px solid #E0E0E0;
                font-weight: bold;
            }
        """)
        
    def setColumnCount(self, count: int):
        """Define o número de colunas."""
        super().setColumnCount(count)
        self.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
    def setRowCount(self, count: int):
        """Define o número de linhas."""
        super().setRowCount(count)
        self.verticalHeader().setDefaultSectionSize(30)
        
    def clearContents(self):
        """Limpa o conteúdo da tabela."""
        super().clearContents()
        self.setRowCount(0)
        
    def addRow(self, items: list):
        """Adiciona uma linha à tabela."""
        row = self.rowCount()
        self.insertRow(row)
        for col, item in enumerate(items):
            self.setItem(row, col, item)
            
    def removeRow(self, row: int):
        """Remove uma linha da tabela."""
        super().removeRow(row)
        
    def getSelectedRow(self) -> int:
        """Retorna a linha selecionada."""
        selected = self.selectedItems()
        if not selected:
            return -1
        return selected[0].row()
        
    def getRowData(self, row: int) -> list:
        """Retorna os dados de uma linha."""
        data = []
        for col in range(self.columnCount()):
            item = self.item(row, col)
            data.append(item.text() if item else "")
        return data 