"""
Diálogos da Interface
====================

Este módulo contém diálogos personalizados para a interface.
"""

from .confirmation_dialog import ProductActionDialog
from .medicine_choice_dialog import MedicineChoiceDialog

__all__ = [
    'ProductActionDialog',
    'MedicineChoiceDialog'
] 