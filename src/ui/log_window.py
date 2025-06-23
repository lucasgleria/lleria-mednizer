from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
                             QPushButton, QLabel, QFileDialog)
from PyQt5.QtCore import Qt, pyqtSignal, QDateTime
from PyQt5.QtGui import QTextCursor

from .widgets import (StyledButton, StyledTextEdit, StyledFrame, StyledLabel)
from .styles import Styles

class LogWindow(QWidget):
    """Widget de log."""
    clear_triggered = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        """Configura a interface."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)
        
        # Frame superior
        top_frame = StyledFrame()
        top_layout = QHBoxLayout(top_frame)
        top_layout.setContentsMargins(5, 5, 5, 5)
        
        # Título
        title_label = StyledLabel("Log do Sistema")
        top_layout.addWidget(title_label)
        top_layout.addStretch()
        
        # Botões
        self.clear_button = StyledButton("Limpar")
        self.save_button = StyledButton("Salvar")
        
        top_layout.addWidget(self.clear_button)
        top_layout.addWidget(self.save_button)
        
        layout.addWidget(top_frame)
        
        # Área de texto
        self.log_text = StyledTextEdit()
        self.log_text.setReadOnly(True)
        layout.addWidget(self.log_text)
        
        # Conecta sinais
        self.clear_button.clicked.connect(self.clear)
        self.save_button.clicked.connect(self.save)
        
    def append(self, text, level="INFO"):
        """Adiciona uma mensagem ao log."""
        cursor = self.log_text.textCursor()
        cursor.movePosition(QTextCursor.End)
        
        # Formata a mensagem
        timestamp = QDateTime.currentDateTime().toString("yyyy-MM-dd hh:mm:ss")
        formatted_text = f"[{timestamp}] [{level}] {text}\n"
        
        # Define a cor baseada no nível
        if level == "ERROR":
            color = "#FF0000"  # Vermelho
        elif level == "WARNING":
            color = "#FFA500"  # Laranja
        elif level == "SUCCESS":
            color = "#008000"  # Verde
        else:
            color = "#000000"  # Preto
            
        # Insere o texto formatado
        cursor.insertHtml(f'<span style="color: {color};">{formatted_text}</span>')
        
        # Rola para o final
        self.log_text.setTextCursor(cursor)
        self.log_text.ensureCursorVisible()
        
    def clear(self):
        """Limpa o log."""
        self.log_text.clear()
        self.clear_triggered.emit()
        
    def save(self):
        """Salva o log em um arquivo."""
        # Gera nome do arquivo
        timestamp = QDateTime.currentDateTime().toString("yyyyMMdd_hhmmss")
        default_name = f"log_{timestamp}.txt"
        
        # Abre diálogo para salvar
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Salvar Log",
            default_name,
            "Arquivos de Texto (*.txt)"
        )
        
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(self.log_text.toPlainText())
                self.append("Log salvo com sucesso!", "SUCCESS")
            except Exception as e:
                self.append(f"Erro ao salvar log: {str(e)}", "ERROR")
                
    def get_text(self):
        """Retorna o texto do log."""
        return self.log_text.toPlainText()
        
    def set_text(self, text):
        """Define o texto do log."""
        self.log_text.setPlainText(text) 