"""
Interface do Usuário
==================

Este módulo contém os componentes da interface gráfica.

Componentes:
- MainWindow: Janela principal da aplicação
- ConfigWindow: Janela de configurações
- AddProductWindow: Janela para adicionar produtos
- ProductsWindow: Janela para exibir produtos
- PreviewWindow: Janela de visualização
- LogWindow: Widget para exibição de logs
- Widgets: Widgets personalizados utilizados na interface
- Styles: Estilos aplicados à interface
"""

from .main_window import MainWindow
from .config_window import ConfigWindow
from .add_product_window import AddProductWindow
from .products_window import ProductsWindow
from .preview_window import PreviewWindow
from .log_window import LogWindow
from .widgets import (
    StyledButton,
    StyledTableWidget,
    SearchWidget,
    StatusWidget,
    StyledFrame,
    ImageLabel,
    StyledLabel,
    StyledTextEdit,
    ArduinoMonitorWidget,
    ArduinoControlWidget
)
from .styles import Styles

# Exporta os widgets como um dicionário
Widgets = {
    "StyledButton": StyledButton,
    "StyledTableWidget": StyledTableWidget,
    "SearchWidget": SearchWidget,
    "StatusWidget": StatusWidget,
    "StyledFrame": StyledFrame,
    "ImageLabel": ImageLabel,
    "StyledLabel": StyledLabel,
    "StyledTextEdit": StyledTextEdit,
    "ArduinoMonitorWidget": ArduinoMonitorWidget,
    "ArduinoControlWidget": ArduinoControlWidget
}

__all__ = [
    "MainWindow",
    "ConfigWindow",
    "AddProductWindow",
    "ProductsWindow",
    "PreviewWindow",
    "LogWindow",
    "Widgets",
    "Styles"
] 