"""
Estilos da Interface
=================

Este módulo contém os estilos utilizados na interface.
"""

from PyQt5.QtGui import QFont, QColor, QPalette
from PyQt5.QtCore import Qt

class Styles:
    """Estilos da interface."""
    
    # Cores
    PRIMARY_COLOR = "#2196F3"
    SECONDARY_COLOR = "#FFC107"
    SUCCESS_COLOR = "#4CAF50"
    ERROR_COLOR = "#F44336"
    WARNING_COLOR = "#FF9800"
    INFO_COLOR = "#2196F3"
    
    # Cores de Texto
    TEXT_PRIMARY = "#212121"
    TEXT_SECONDARY = "#757575"
    TEXT_DISABLED = "#9E9E9E"
    
    # Cores de Fundo
    BACKGROUND_PRIMARY = "#FFFFFF"
    BACKGROUND_SECONDARY = "#F5F5F5"
    BACKGROUND_DISABLED = "#EEEEEE"
    
    # Aliases para compatibilidade
    BG_PRIMARY = BACKGROUND_PRIMARY
    BG_SECONDARY = BACKGROUND_SECONDARY
    
    # Tamanhos
    WINDOW_MIN_WIDTH = 800
    WINDOW_MIN_HEIGHT = 600
    BUTTON_MIN_WIDTH = 100
    BUTTON_MIN_HEIGHT = 32
    INPUT_MIN_WIDTH = 200
    INPUT_MIN_HEIGHT = 32
    
    # Margens e Padding
    MARGIN = 8
    PADDING = 4
    SPACING = 8
    
    @classmethod
    def get_application_style(cls) -> str:
        """Retorna o estilo da aplicação."""
        return f"""
            QMainWindow {{
                background-color: {cls.BACKGROUND_PRIMARY};
            }}
            
            QWidget {{
                font-family: "Segoe UI", Arial, sans-serif;
                font-size: 12px;
                color: {cls.TEXT_PRIMARY};
            }}
            
            QPushButton {{
                background-color: {cls.PRIMARY_COLOR};
                color: white;
                border: none;
                border-radius: 4px;
                padding: {cls.PADDING}px;
                min-width: {cls.BUTTON_MIN_WIDTH}px;
                min-height: {cls.BUTTON_MIN_HEIGHT}px;
            }}
            
            QPushButton:hover {{
                background-color: {cls.PRIMARY_COLOR}dd;
            }}
            
            QPushButton:pressed {{
                background-color: {cls.PRIMARY_COLOR}bb;
            }}
            
            QPushButton:disabled {{
                background-color: {cls.TEXT_DISABLED};
            }}
            
            QLineEdit, QTextEdit, QComboBox {{
                border: 1px solid {cls.TEXT_DISABLED};
                border-radius: 4px;
                padding: {cls.PADDING}px;
                min-width: {cls.INPUT_MIN_WIDTH}px;
                min-height: {cls.INPUT_MIN_HEIGHT}px;
            }}
            
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus {{
                border-color: {cls.PRIMARY_COLOR};
            }}
            
            QLabel {{
                color: {cls.TEXT_PRIMARY};
            }}
            
            QTableWidget {{
                border: 1px solid {cls.TEXT_DISABLED};
                border-radius: 4px;
                gridline-color: {cls.TEXT_DISABLED};
            }}
            
            QTableWidget::item {{
                padding: {cls.PADDING}px;
            }}
            
            QTableWidget::item:selected {{
                background-color: {cls.PRIMARY_COLOR}33;
            }}
            
            QHeaderView::section {{
                background-color: {cls.BACKGROUND_SECONDARY};
                padding: {cls.PADDING}px;
                border: none;
                border-right: 1px solid {cls.TEXT_DISABLED};
                border-bottom: 1px solid {cls.TEXT_DISABLED};
            }}
            
            QMenuBar {{
                background-color: {cls.BACKGROUND_PRIMARY};
                border-bottom: 1px solid {cls.TEXT_DISABLED};
            }}
            
            QMenuBar::item {{
                padding: {cls.PADDING}px;
            }}
            
            QMenuBar::item:selected {{
                background-color: {cls.PRIMARY_COLOR}33;
            }}
            
            QMenu {{
                background-color: {cls.BACKGROUND_PRIMARY};
                border: 1px solid {cls.TEXT_DISABLED};
            }}
            
            QMenu::item {{
                padding: {cls.PADDING}px;
            }}
            
            QMenu::item:selected {{
                background-color: {cls.PRIMARY_COLOR}33;
            }}
            
            QStatusBar {{
                background-color: {cls.BACKGROUND_SECONDARY};
                border-top: 1px solid {cls.TEXT_DISABLED};
            }}
            
            QToolBar {{
                background-color: {cls.BACKGROUND_PRIMARY};
                border-bottom: 1px solid {cls.TEXT_DISABLED};
                spacing: {cls.SPACING}px;
            }}
            
            QToolButton {{
                border: none;
                padding: {cls.PADDING}px;
            }}
            
            QToolButton:hover {{
                background-color: {cls.PRIMARY_COLOR}33;
            }}
            
            QScrollBar:vertical {{
                border: none;
                background-color: {cls.BACKGROUND_SECONDARY};
                width: 12px;
                margin: 0px;
            }}
            
            QScrollBar::handle:vertical {{
                background-color: {cls.TEXT_DISABLED};
                min-height: 20px;
                border-radius: 6px;
            }}
            
            QScrollBar::handle:vertical:hover {{
                background-color: {cls.TEXT_SECONDARY};
            }}
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
            
            QScrollBar:horizontal {{
                border: none;
                background-color: {cls.BACKGROUND_SECONDARY};
                height: 12px;
                margin: 0px;
            }}
            
            QScrollBar::handle:horizontal {{
                background-color: {cls.TEXT_DISABLED};
                min-width: 20px;
                border-radius: 6px;
            }}
            
            QScrollBar::handle:horizontal:hover {{
                background-color: {cls.TEXT_SECONDARY};
            }}
            
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
                width: 0px;
            }}
        """
    
    @classmethod
    def get_button_style(cls, color: str = None) -> str:
        """Retorna o estilo para botões."""
        button_color = color or cls.PRIMARY_COLOR
        return f"""
            QPushButton {{
                background-color: {button_color};
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-weight: bold;
                min-width: 80px;
                min-height: 32px;
            }}
            
            QPushButton:hover {{
                background-color: {button_color}dd;
            }}
            
            QPushButton:pressed {{
                background-color: {button_color}bb;
            }}
            
            QPushButton:disabled {{
                background-color: {cls.TEXT_DISABLED};
                color: {cls.TEXT_SECONDARY};
            }}
        """
    
    @classmethod
    def get_input_style(cls) -> str:
        """Retorna o estilo para campos de entrada."""
        return f"""
            QLineEdit, QTextEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
                border: 1px solid {cls.TEXT_DISABLED};
                border-radius: 4px;
                padding: 8px;
                background-color: white;
                min-width: 200px;
                min-height: 32px;
            }}
            
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
                border-color: {cls.PRIMARY_COLOR};
                outline: none;
            }}
            
            QLineEdit:disabled, QTextEdit:disabled, QComboBox:disabled, QSpinBox:disabled, QDoubleSpinBox:disabled {{
                background-color: {cls.BACKGROUND_DISABLED};
                color: {cls.TEXT_DISABLED};
            }}
        """
    
    @classmethod
    def get_table_style(cls) -> str:
        """Retorna o estilo para tabelas."""
        return f"""
            QTableWidget {{
                border: 1px solid {cls.TEXT_DISABLED};
                border-radius: 4px;
                background-color: white;
                gridline-color: {cls.TEXT_DISABLED};
                selection-background-color: {cls.PRIMARY_COLOR}33;
            }}
            
            QTableWidget::item {{
                padding: 8px;
                border-bottom: 1px solid {cls.BACKGROUND_SECONDARY};
            }}
            
            QTableWidget::item:selected {{
                background-color: {cls.PRIMARY_COLOR}33;
                color: {cls.TEXT_PRIMARY};
            }}
            
            QTableWidget::item:hover {{
                background-color: {cls.BACKGROUND_SECONDARY};
            }}
            
            QHeaderView::section {{
                background-color: {cls.BACKGROUND_SECONDARY};
                padding: 8px;
                border: none;
                border-right: 1px solid {cls.TEXT_DISABLED};
                border-bottom: 1px solid {cls.TEXT_DISABLED};
                font-weight: bold;
            }}
            
            QHeaderView::section:hover {{
                background-color: {cls.PRIMARY_COLOR}22;
            }}
        """
    
    @classmethod
    def get_label_style(cls) -> str:
        """Retorna o estilo para labels."""
        return f"""
            QLabel {{
                color: {cls.TEXT_PRIMARY};
                padding: 4px;
            }}
            
            QLabel[class="title"] {{
                font-size: 18px;
                font-weight: bold;
                color: {cls.PRIMARY_COLOR};
            }}
            
            QLabel[class="subtitle"] {{
                font-size: 14px;
                font-weight: bold;
                color: {cls.TEXT_SECONDARY};
            }}
            
            QLabel[class="error"] {{
                color: {cls.ERROR_COLOR};
                font-weight: bold;
            }}
            
            QLabel[class="success"] {{
                color: {cls.SUCCESS_COLOR};
                font-weight: bold;
            }}
        """
    
    @classmethod
    def get_window_style(cls) -> str:
        """Retorna o estilo para janelas."""
        return f"""
            QMainWindow {{
                background-color: {cls.BACKGROUND_PRIMARY};
            }}
            
            QDialog {{
                background-color: {cls.BACKGROUND_PRIMARY};
            }}
        """
    
    @classmethod
    def get_status_bar_style(cls) -> str:
        """Retorna o estilo para barras de status."""
        return f"""
            QStatusBar {{
                background-color: {cls.BACKGROUND_SECONDARY};
                border-top: 1px solid {cls.TEXT_DISABLED};
                padding: 4px;
            }}
            
            QStatusBar::item {{
                border: none;
            }}
        """
    
    @classmethod
    def get_menu_bar_style(cls) -> str:
        """Retorna o estilo para barras de menu."""
        return f"""
            QMenuBar {{
                background-color: {cls.BACKGROUND_PRIMARY};
                border-bottom: 1px solid {cls.TEXT_DISABLED};
                padding: 4px;
            }}
            
            QMenuBar::item {{
                padding: 8px 12px;
                border-radius: 4px;
            }}
            
            QMenuBar::item:selected {{
                background-color: {cls.PRIMARY_COLOR}33;
            }}
            
            QMenuBar::item:pressed {{
                background-color: {cls.PRIMARY_COLOR}66;
            }}
            
            QMenu {{
                background-color: {cls.BACKGROUND_PRIMARY};
                border: 1px solid {cls.TEXT_DISABLED};
                border-radius: 4px;
                padding: 4px;
            }}
            
            QMenu::item {{
                padding: 8px 12px;
                border-radius: 2px;
            }}
            
            QMenu::item:selected {{
                background-color: {cls.PRIMARY_COLOR}33;
            }}
            
            QMenu::separator {{
                height: 1px;
                background-color: {cls.TEXT_DISABLED};
                margin: 4px 0px;
            }}
        """
    
    @classmethod
    def get_dialog_style(cls) -> str:
        """Retorna o estilo para diálogos."""
        return f"""
            QDialog {{
                background-color: {cls.BACKGROUND_PRIMARY};
            }}
            
            QDialogButtonBox {{
                background-color: {cls.BACKGROUND_SECONDARY};
                border-top: 1px solid {cls.TEXT_DISABLED};
                padding: 8px;
            }}
        """
    
    @classmethod
    def get_toolbar_style(cls) -> str:
        """Retorna o estilo para barras de ferramentas."""
        return f"""
            QToolBar {{
                background-color: {cls.BACKGROUND_PRIMARY};
                border-bottom: 1px solid {cls.TEXT_DISABLED};
                spacing: 4px;
                padding: 4px;
            }}
            
            QToolButton {{
                border: none;
                border-radius: 4px;
                padding: 8px;
                min-width: 32px;
                min-height: 32px;
            }}
            
            QToolButton:hover {{
                background-color: {cls.PRIMARY_COLOR}33;
            }}
            
            QToolButton:pressed {{
                background-color: {cls.PRIMARY_COLOR}66;
            }}
            
            QToolButton:checked {{
                background-color: {cls.PRIMARY_COLOR}44;
            }}
        """
    
    @staticmethod
    def get_font(size=12, bold=False):
        """Retorna uma fonte personalizada."""
        font = QFont("Segoe UI", size)
        font.setBold(bold)
        return font
    
    @staticmethod
    def get_label_style():
        """Retorna o estilo para labels."""
        return f"""
            QLabel {{
                color: {Styles.TEXT_PRIMARY};
            }}
        """
    
    @staticmethod
    def get_window_style():
        """Retorna o estilo para a janela principal."""
        return f"""
            QMainWindow {{
                background-color: {Styles.BACKGROUND_PRIMARY};
            }}
            QWidget {{
                font-family: "Segoe UI", Arial, sans-serif;
                font-size: 12px;
            }}
        """
    
    @staticmethod
    def get_status_bar_style():
        """Retorna o estilo para a barra de status."""
        return f"""
            QStatusBar {{
                background-color: {Styles.BACKGROUND_SECONDARY};
                color: {Styles.TEXT_PRIMARY};
                border-top: 1px solid {Styles.TEXT_DISABLED};
            }}
        """
    
    @staticmethod
    def get_menu_bar_style():
        """Retorna o estilo para a barra de menu."""
        return f"""
            QMenuBar {{
                background-color: {Styles.BACKGROUND_PRIMARY};
                color: {Styles.TEXT_PRIMARY};
                border-bottom: 1px solid {Styles.TEXT_DISABLED};
            }}
            QMenuBar::item:selected {{
                background-color: {Styles.PRIMARY_COLOR};
                color: {Styles.TEXT_LIGHT};
            }}
            QMenu {{
                background-color: {Styles.BACKGROUND_PRIMARY};
                border: 1px solid {Styles.TEXT_DISABLED};
            }}
            QMenu::item:selected {{
                background-color: {Styles.PRIMARY_COLOR};
                color: {Styles.TEXT_LIGHT};
            }}
        """
    
    @staticmethod
    def get_dialog_style():
        """Retorna o estilo para diálogos."""
        return f"""
            QDialog {{
                background-color: {Styles.BACKGROUND_PRIMARY};
            }}
            QDialog QPushButton {{
                min-width: 80px;
            }}
        """
    
    @staticmethod
    def get_toolbar_style():
        """Retorna o estilo para barras de ferramentas."""
        return f"""
            QToolBar {{
                background-color: {Styles.BACKGROUND_SECONDARY};
                border-bottom: 1px solid {Styles.TEXT_DISABLED};
                spacing: {Styles.SPACING}px;
                padding: {Styles.PADDING}px;
            }}
            QToolButton {{
                background-color: transparent;
                border: none;
                padding: {Styles.PADDING}px;
            }}
            QToolButton:hover {{
                background-color: {Styles.PRIMARY_COLOR};
                border-radius: 4px;
            }}
        """ 