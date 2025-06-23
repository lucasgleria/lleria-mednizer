"""
Serviço de Auditoria
===================

Este módulo contém o serviço responsável por logs de auditoria.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional

class AuditService:
    """Serviço de auditoria e logs."""
    
    def __init__(self):
        """Inicializa o serviço."""
        self.log_dir = Path("data/logs")
        self.log_dir.mkdir(parents=True, exist_ok=True)
        
        # Arquivo de log de auditoria
        self.audit_log_file = self.log_dir / "audit.log"
        
    def log_action(self, action: str, user: str = "system", details: Optional[Dict[str, Any]] = None, 
                   success: bool = True) -> None:
        """
        Registra uma ação no log de auditoria.
        
        Args:
            action: Tipo de ação realizada
            user: Usuário que realizou a ação
            details: Detalhes adicionais da ação
            success: Se a ação foi bem-sucedida
        """
        try:
            timestamp = datetime.now().isoformat()
            
            log_entry = {
                'timestamp': timestamp,
                'action': action,
                'user': user,
                'success': success,
                'details': details or {}
            }
            
            # Escreve no arquivo de log
            with open(self.audit_log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
                
        except Exception as e:
            print(f"Erro ao registrar log de auditoria: {str(e)}")
    
    def log_product_action(self, action: str, product_id: int, product_name: str, 
                          user: str = "system", details: Optional[Dict[str, Any]] = None, 
                          success: bool = True) -> None:
        """
        Registra ação relacionada a produto.
        
        Args:
            action: Tipo de ação (create, update, delete, guard, retire)
            product_id: ID do produto
            product_name: Nome do produto
            user: Usuário que realizou a ação
            details: Detalhes adicionais
            success: Se a ação foi bem-sucedida
        """
        action_details = {
            'product_id': product_id,
            'product_name': product_name
        }
        
        if details:
            action_details.update(details)
        
        self.log_action(f"product_{action}", user, action_details, success)
    
    def log_arduino_action(self, action: str, command: str, position: Optional[Dict[str, float]] = None,
                          user: str = "system", success: bool = True) -> None:
        """
        Registra ação relacionada ao Arduino.
        
        Args:
            action: Tipo de ação (connect, disconnect, move, guard, retire)
            command: Comando enviado
            position: Posição (se aplicável)
            user: Usuário que realizou a ação
            success: Se a ação foi bem-sucedida
        """
        details = {
            'command': command,
            'position': position
        }
        
        self.log_action(f"arduino_{action}", user, details, success)
    
    def log_backup_action(self, action: str, backup_path: str, description: str = "",
                         user: str = "system", success: bool = True) -> None:
        """
        Registra ação relacionada a backup.
        
        Args:
            action: Tipo de ação (create, restore, delete)
            backup_path: Caminho do backup
            description: Descrição do backup
            user: Usuário que realizou a ação
            success: Se a ação foi bem-sucedida
        """
        details = {
            'backup_path': backup_path,
            'description': description
        }
        
        self.log_action(f"backup_{action}", user, details, success)
    
    def log_export_action(self, action: str, format: str, file_path: str, record_count: int,
                         user: str = "system", success: bool = True) -> None:
        """
        Registra ação de exportação.
        
        Args:
            action: Tipo de ação (export)
            format: Formato de exportação (csv, json, excel)
            file_path: Caminho do arquivo exportado
            record_count: Número de registros exportados
            user: Usuário que realizou a ação
            success: Se a ação foi bem-sucedida
        """
        details = {
            'format': format,
            'file_path': file_path,
            'record_count': record_count
        }
        
        self.log_action(f"export_{action}", user, details, success)
    
    def get_audit_logs(self, limit: int = 100, action_filter: Optional[str] = None) -> list:
        """
        Obtém logs de auditoria.
        
        Args:
            limit: Número máximo de logs a retornar
            action_filter: Filtro por tipo de ação
            
        Returns:
            list: Lista de logs de auditoria
        """
        logs = []
        
        try:
            if not self.audit_log_file.exists():
                return logs
            
            with open(self.audit_log_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            # Processa as linhas do log
            for line in lines[-limit:]:  # Pega as últimas linhas
                try:
                    log_entry = json.loads(line.strip())
                    
                    # Aplica filtro se especificado
                    if action_filter and not log_entry.get('action', '').startswith(action_filter):
                        continue
                    
                    logs.append(log_entry)
                    
                except json.JSONDecodeError:
                    continue  # Ignora linhas inválidas
            
            # Ordena por timestamp (mais recente primeiro)
            logs.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
            
        except Exception as e:
            print(f"Erro ao ler logs de auditoria: {str(e)}")
        
        return logs
    
    def clear_old_logs(self, days: int = 30) -> int:
        """
        Remove logs antigos.
        
        Args:
            days: Número de dias para manter logs
            
        Returns:
            int: Número de logs removidos
        """
        try:
            if not self.audit_log_file.exists():
                return 0
            
            cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
            removed_count = 0
            
            # Lê todos os logs
            with open(self.audit_log_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            # Filtra logs antigos
            new_lines = []
            for line in lines:
                try:
                    log_entry = json.loads(line.strip())
                    timestamp = datetime.fromisoformat(log_entry.get('timestamp', '')).timestamp()
                    
                    if timestamp >= cutoff_date:
                        new_lines.append(line)
                    else:
                        removed_count += 1
                        
                except (json.JSONDecodeError, ValueError):
                    new_lines.append(line)  # Mantém linhas inválidas
            
            # Reescreve o arquivo
            with open(self.audit_log_file, 'w', encoding='utf-8') as f:
                f.writelines(new_lines)
            
            print(f"Removidos {removed_count} logs antigos")
            return removed_count
            
        except Exception as e:
            print(f"Erro ao limpar logs antigos: {str(e)}")
            return 0 