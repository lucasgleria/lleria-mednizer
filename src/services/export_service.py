"""
Serviço de Exportação
====================

Este módulo contém o serviço responsável por exportação de dados.
"""

import os
import json
import csv
import pandas as pd
from pathlib import Path
from typing import List, Dict, Any
import openpyxl

from .audit_service import AuditService

class ExportService:
    """Serviço de exportação de dados."""
    
    def __init__(self):
        """Inicializa o serviço."""
        self.audit_service = AuditService()
        self.supported_formats = {
            "csv": self._export_csv,
            "json": self._export_json,
            "xlsx": self._export_excel
        }
        
    def export_results(self, results: List[Dict[str, Any]], file_path: str) -> bool:
        """
        Exporta os resultados para o arquivo especificado.
        
        Args:
            results: Lista de resultados para exportar
            file_path: Caminho do arquivo de destino
            
        Returns:
            bool: True se exportação foi bem-sucedida
        """
        try:
            file_path = Path(file_path)
            file_extension = file_path.suffix.lower()
            
            # Determina o formato baseado na extensão
            if file_extension == '.csv':
                format_type = 'csv'
            elif file_extension == '.json':
                format_type = 'json'
            elif file_extension == '.xlsx':
                format_type = 'excel'
            else:
                raise ValueError(f"Formato não suportado: {file_extension}")
            
            # Exporta os dados
            success = self.supported_formats[format_type](results, file_path)
            
            if success:
                # Registra na auditoria
                self.audit_service.log_export_action(
                    "export", format_type, str(file_path), len(results)
                )
            
            return success
            
        except Exception as e:
            print(f"Erro na exportação: {str(e)}")
            
            # Registra erro na auditoria
            self.audit_service.log_export_action(
                "export", "unknown", str(file_path), len(results), success=False
            )
            
            return False
            
    def _export_csv(self, results: List[Dict[str, Any]], filepath: str) -> bool:
        """Exporta os resultados para CSV."""
        try:
            with open(filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["field", "value", "confidence"])
                writer.writeheader()
                writer.writerows(results)
            return True
            
        except Exception as e:
            print(f"Erro ao exportar CSV: {str(e)}")
            return False
            
    def _export_json(self, results: List[Dict[str, Any]], filepath: str) -> bool:
        """Exporta os resultados para JSON."""
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            return True
            
        except Exception as e:
            print(f"Erro ao exportar JSON: {str(e)}")
            return False
            
    def _export_excel(self, results: List[Dict[str, Any]], filepath: str) -> bool:
        """Exporta os resultados para Excel (.xlsx)."""
        try:
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Produtos"
            if not results:
                wb.save(filepath)
                return True
            # Cabeçalhos
            headers = list(results[0].keys())
            ws.append(headers)
            # Dados
            for row in results:
                ws.append([row.get(h, "") for h in headers])
            wb.save(filepath)
            return True
        except Exception as e:
            print(f"Erro ao exportar Excel: {str(e)}")
            return False 