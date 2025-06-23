"""
Banco de Dados SQLite
===================

Este módulo contém a implementação do banco de dados SQLite.
"""

import os
import sqlite3
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple

from src.database.database import Database
from src.config.paths import DB_FILE, get_database_path

class SQLiteDatabase(Database):
    """Implementação do banco de dados SQLite."""
    
    def __init__(self):
        """Inicializa o banco de dados SQLite."""
        super().__init__()
        self.db_path = get_database_path()
        
    def connect(self) -> bool:
        """Conecta ao banco de dados SQLite."""
        try:
            # Garante que o diretório existe
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            
            # Conecta ao banco
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
            self.cursor = self.connection.cursor()
            
            # Habilita chaves estrangeiras
            self.connection.execute("PRAGMA foreign_keys = ON")
            
            return True
            
        except Exception as e:
            print(f"Erro ao conectar ao banco de dados SQLite: {str(e)}")
            return False
            
    def get_tables(self) -> List[str]:
        """Retorna a lista de tabelas do banco."""
        try:
            if not self.cursor:
                return []
                
            self.cursor.execute("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name NOT LIKE 'sqlite_%'
            """)
            
            return [row[0] for row in self.cursor.fetchall()]
            
        except Exception as e:
            print(f"Erro ao listar tabelas: {str(e)}")
            return []
            
    def get_table_info(self, table: str) -> List[Dict[str, Any]]:
        """Retorna informações sobre uma tabela."""
        try:
            if not self.cursor:
                return []
                
            self.cursor.execute(f"PRAGMA table_info({table})")
            return [dict(row) for row in self.cursor.fetchall()]
            
        except Exception as e:
            print(f"Erro ao obter informações da tabela: {str(e)}")
            return []
            
    def get_table_count(self, table: str) -> int:
        """Retorna o número de registros em uma tabela."""
        try:
            if not self.cursor:
                return 0
                
            self.cursor.execute(f"SELECT COUNT(*) FROM {table}")
            return self.cursor.fetchone()[0]
            
        except Exception as e:
            print(f"Erro ao contar registros: {str(e)}")
            return 0
            
    def vacuum(self) -> bool:
        """Executa o comando VACUUM para otimizar o banco."""
        try:
            if not self.connection:
                return False
                
            self.connection.execute("VACUUM")
            return True
            
        except Exception as e:
            print(f"Erro ao otimizar banco: {str(e)}")
            return False

    def create_tables(self) -> bool:
        """Cria as tabelas do banco de dados."""
        try:
            if not self.connected:
                self.connect()
                
            # Tabela de configurações
            self.execute("""
                CREATE TABLE IF NOT EXISTS configs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    key TEXT NOT NULL UNIQUE,
                    value TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Tabela de documentos
            self.execute("""
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    type TEXT NOT NULL,
                    path TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Tabela de extrações
            self.execute("""
                CREATE TABLE IF NOT EXISTS extractions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    document_id INTEGER NOT NULL,
                    field TEXT NOT NULL,
                    value TEXT NOT NULL,
                    confidence REAL NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (document_id) REFERENCES documents (id)
                )
            """)
            
            # Tabela de logs
            self.execute("""
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    level TEXT NOT NULL,
                    message TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            return True
            
        except Exception as e:
            print(f"Erro ao criar tabelas: {str(e)}")
            return False
            
    def get_config(self, key: str) -> Optional[str]:
        """Obtém uma configuração."""
        try:
            if not self.connected:
                self.connect()
                
            # Busca a configuração
            row = self.fetch_one(
                "SELECT value FROM configs WHERE key = ?",
                (key,)
            )
            
            return row["value"] if row else None
            
        except Exception as e:
            print(f"Erro ao obter configuração: {str(e)}")
            return None
            
    def set_config(self, key: str, value: str) -> bool:
        """Define uma configuração."""
        try:
            if not self.connected:
                self.connect()
                
            # Verifica se a configuração existe
            exists = self.exists("configs", "key = ?", (key,))
            
            if exists:
                # Atualiza a configuração
                return self.update(
                    "configs",
                    {"value": value, "updated_at": "CURRENT_TIMESTAMP"},
                    "key = ?",
                    (key,)
                )
            else:
                # Insere a configuração
                return self.insert("configs", {
                    "key": key,
                    "value": value
                }) is not None
            
        except Exception as e:
            print(f"Erro ao definir configuração: {str(e)}")
            return False
            
    def get_document(self, document_id: int) -> Optional[Dict[str, Any]]:
        """Obtém um documento."""
        try:
            if not self.connected:
                self.connect()
                
            # Busca o documento
            return self.fetch_one(
                "SELECT * FROM documents WHERE id = ?",
                (document_id,)
            )
            
        except Exception as e:
            print(f"Erro ao obter documento: {str(e)}")
            return None
            
    def get_documents(self, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """Obtém documentos."""
        try:
            if not self.connected:
                self.connect()
                
            # Prepara a query
            query = "SELECT * FROM documents"
            params = ()
            
            if status:
                query += " WHERE status = ?"
                params = (status,)
                
            query += " ORDER BY created_at DESC"
            
            # Busca os documentos
            return self.fetch_all(query, params)
            
        except Exception as e:
            print(f"Erro ao obter documentos: {str(e)}")
            return []
            
    def add_document(self, name: str, type: str, path: str, status: str) -> Optional[int]:
        """Adiciona um documento."""
        try:
            if not self.connected:
                self.connect()
                
            # Insere o documento
            return self.insert("documents", {
                "name": name,
                "type": type,
                "path": path,
                "status": status
            })
            
        except Exception as e:
            print(f"Erro ao adicionar documento: {str(e)}")
            return None
            
    def update_document(self, document_id: int, status: str) -> bool:
        """Atualiza um documento."""
        try:
            if not self.connected:
                self.connect()
                
            # Atualiza o documento
            return self.update(
                "documents",
                {"status": status, "updated_at": "CURRENT_TIMESTAMP"},
                "id = ?",
                (document_id,)
            )
            
        except Exception as e:
            print(f"Erro ao atualizar documento: {str(e)}")
            return False
            
    def delete_document(self, document_id: int) -> bool:
        """Remove um documento."""
        try:
            if not self.connected:
                self.connect()
                
            # Inicia uma transação
            if not self.begin_transaction():
                return False
                
            try:
                # Remove as extrações
                if not self.delete("extractions", "document_id = ?", (document_id,)):
                    raise Exception("Erro ao remover extrações")
                    
                # Remove o documento
                if not self.delete("documents", "id = ?", (document_id,)):
                    raise Exception("Erro ao remover documento")
                    
                # Confirma a transação
                return self.commit_transaction()
                
            except Exception as e:
                # Cancela a transação
                self.rollback_transaction()
                raise e
            
        except Exception as e:
            print(f"Erro ao remover documento: {str(e)}")
            return False
            
    def get_extractions(self, document_id: int) -> List[Dict[str, Any]]:
        """Obtém extrações de um documento."""
        try:
            if not self.connected:
                self.connect()
                
            # Busca as extrações
            return self.fetch_all(
                "SELECT * FROM extractions WHERE document_id = ? ORDER BY field",
                (document_id,)
            )
            
        except Exception as e:
            print(f"Erro ao obter extrações: {str(e)}")
            return []
            
    def add_extraction(self, document_id: int, field: str, value: str, confidence: float) -> Optional[int]:
        """Adiciona uma extração."""
        try:
            if not self.connected:
                self.connect()
                
            # Insere a extração
            return self.insert("extractions", {
                "document_id": document_id,
                "field": field,
                "value": value,
                "confidence": confidence
            })
            
        except Exception as e:
            print(f"Erro ao adicionar extração: {str(e)}")
            return None
            
    def update_extraction(self, extraction_id: int, value: str, confidence: float) -> bool:
        """Atualiza uma extração."""
        try:
            if not self.connected:
                self.connect()
                
            # Atualiza a extração
            return self.update(
                "extractions",
                {
                    "value": value,
                    "confidence": confidence,
                    "updated_at": "CURRENT_TIMESTAMP"
                },
                "id = ?",
                (extraction_id,)
            )
            
        except Exception as e:
            print(f"Erro ao atualizar extração: {str(e)}")
            return False
            
    def delete_extraction(self, extraction_id: int) -> bool:
        """Remove uma extração."""
        try:
            if not self.connected:
                self.connect()
                
            # Remove a extração
            return self.delete("extractions", "id = ?", (extraction_id,))
            
        except Exception as e:
            print(f"Erro ao remover extração: {str(e)}")
            return False
            
    def add_log(self, level: str, message: str) -> Optional[int]:
        """Adiciona um log."""
        try:
            if not self.connected:
                self.connect()
                
            # Insere o log
            return self.insert("logs", {
                "level": level,
                "message": message
            })
            
        except Exception as e:
            print(f"Erro ao adicionar log: {str(e)}")
            return None
            
    def get_logs(self, level: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Obtém logs."""
        try:
            if not self.connected:
                self.connect()
                
            # Prepara a query
            query = "SELECT * FROM logs"
            params = ()
            
            if level:
                query += " WHERE level = ?"
                params = (level,)
                
            query += " ORDER BY created_at DESC LIMIT ?"
            params += (limit,)
            
            # Busca os logs
            return self.fetch_all(query, params)
            
        except Exception as e:
            print(f"Erro ao obter logs: {str(e)}")
            return []
            
    def clear_logs(self) -> bool:
        """Limpa os logs."""
        try:
            if not self.connected:
                self.connect()
                
            # Remove os logs
            return self.execute("DELETE FROM logs")
            
        except Exception as e:
            print(f"Erro ao limpar logs: {str(e)}")
            return False 