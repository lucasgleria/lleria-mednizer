"""
Serviço de Backup
================

Este módulo contém o serviço responsável por backup e restauração de dados.
"""

import os
import shutil
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

class BackupService:
    """Serviço de backup e restauração."""
    
    def __init__(self):
        """Inicializa o serviço."""
        self.backup_dir = Path("data/backups")
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        
    def create_backup(self, description: str = "") -> str:
        """
        Cria um backup do banco de dados.
        
        Args:
            description: Descrição opcional do backup
            
        Returns:
            str: Caminho do arquivo de backup criado
        """
        try:
            # Caminho do banco original
            db_path = Path("data/database/database.db")
            if not db_path.exists():
                raise FileNotFoundError("Banco de dados não encontrado")
            
            # Nome do arquivo de backup
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"backup_{timestamp}.db"
            if description:
                backup_name = f"backup_{timestamp}_{description.replace(' ', '_')}.db"
            
            backup_path = self.backup_dir / backup_name
            
            # Copia o banco de dados
            shutil.copy2(db_path, backup_path)
            
            # Cria arquivo de metadados
            metadata_path = backup_path.with_suffix('.json')
            metadata = {
                'timestamp': timestamp,
                'description': description,
                'original_size': db_path.stat().st_size,
                'backup_size': backup_path.stat().st_size,
                'version': '1.0'
            }
            
            import json
            with open(metadata_path, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
            
            print(f"Backup criado: {backup_path}")
            return str(backup_path)
            
        except Exception as e:
            print(f"Erro ao criar backup: {str(e)}")
            raise
    
    def restore_backup(self, backup_path: str) -> bool:
        """
        Restaura um backup.
        
        Args:
            backup_path: Caminho do arquivo de backup
            
        Returns:
            bool: True se restauração foi bem-sucedida
        """
        try:
            backup_path = Path(backup_path)
            if not backup_path.exists():
                raise FileNotFoundError("Arquivo de backup não encontrado")
            
            # Caminho do banco original
            db_path = Path("data/database/database.db")
            
            # Cria backup do banco atual antes de restaurar
            current_backup = self.create_backup("before_restore")
            
            # Restaura o backup
            shutil.copy2(backup_path, db_path)
            
            print(f"Backup restaurado: {backup_path}")
            return True
            
        except Exception as e:
            print(f"Erro ao restaurar backup: {str(e)}")
            return False
    
    def list_backups(self) -> List[Dict[str, Any]]:
        """
        Lista todos os backups disponíveis.
        
        Returns:
            List[Dict]: Lista de backups com informações
        """
        backups = []
        
        try:
            for backup_file in self.backup_dir.glob("backup_*.db"):
                metadata_file = backup_file.with_suffix('.json')
                
                backup_info = {
                    'path': str(backup_file),
                    'name': backup_file.name,
                    'size': backup_file.stat().st_size,
                    'created': datetime.fromtimestamp(backup_file.stat().st_mtime),
                    'description': ''
                }
                
                # Carrega metadados se existir
                if metadata_file.exists():
                    import json
                    with open(metadata_file, 'r', encoding='utf-8') as f:
                        metadata = json.load(f)
                        backup_info['description'] = metadata.get('description', '')
                        backup_info['timestamp'] = metadata.get('timestamp', '')
                
                backups.append(backup_info)
            
            # Ordena por data de criação (mais recente primeiro)
            backups.sort(key=lambda x: x['created'], reverse=True)
            
        except Exception as e:
            print(f"Erro ao listar backups: {str(e)}")
        
        return backups
    
    def delete_backup(self, backup_path: str) -> bool:
        """
        Remove um backup.
        
        Args:
            backup_path: Caminho do arquivo de backup
            
        Returns:
            bool: True se remoção foi bem-sucedida
        """
        try:
            backup_path = Path(backup_path)
            if not backup_path.exists():
                return False
            
            # Remove arquivo de backup
            backup_path.unlink()
            
            # Remove arquivo de metadados se existir
            metadata_path = backup_path.with_suffix('.json')
            if metadata_path.exists():
                metadata_path.unlink()
            
            print(f"Backup removido: {backup_path}")
            return True
            
        except Exception as e:
            print(f"Erro ao remover backup: {str(e)}")
            return False
    
    def cleanup_old_backups(self, keep_count: int = 10) -> int:
        """
        Remove backups antigos, mantendo apenas os mais recentes.
        
        Args:
            keep_count: Número de backups mais recentes para manter
            
        Returns:
            int: Número de backups removidos
        """
        try:
            backups = self.list_backups()
            
            if len(backups) <= keep_count:
                return 0
            
            # Remove backups antigos
            removed_count = 0
            for backup in backups[keep_count:]:
                if self.delete_backup(backup['path']):
                    removed_count += 1
            
            print(f"Removidos {removed_count} backups antigos")
            return removed_count
            
        except Exception as e:
            print(f"Erro ao limpar backups antigos: {str(e)}")
            return 0 