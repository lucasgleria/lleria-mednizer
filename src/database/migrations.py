"""
Migrações do Banco de Dados
========================

Este módulo contém as funções para criar e atualizar as tabelas do banco de dados.
"""

import os
import sqlite3
from pathlib import Path
from typing import List, Dict, Any

from .sqlite_database import SQLiteDatabase
from ..config.paths import get_database_path

def create_tables(db: SQLiteDatabase) -> bool:
    """Cria as tabelas do banco de dados."""
    try:
        # Tabela de produtos (para compatibilidade com o sistema antigo)
        db.execute("""
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                registro TEXT,
                eixo_x REAL,
                eixo_z REAL,
                quantidade REAL,
                medida TEXT,
                path_imagem TEXT,
                validade TEXT,
                nota_fiscal_pdf_path TEXT,
                data_criacao TEXT,
                temperatura REAL,
                umidade REAL,
                ultima_atualizacao TEXT,
                data_guardada TEXT,
                data_retirada TEXT
            )
        """)
        
        # Tabela de imagens (para compatibilidade com o sistema antigo)
        db.execute("""
            CREATE TABLE IF NOT EXISTS imagens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                path TEXT NOT NULL,
                data_upload TEXT,
                tipo TEXT
            )
        """)
        
        # Tabela de PDFs (para compatibilidade com o sistema antigo)
        db.execute("""
            CREATE TABLE IF NOT EXISTS pdfs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                path TEXT NOT NULL,
                data_upload TEXT,
                produto_id INTEGER,
                FOREIGN KEY (produto_id) REFERENCES produtos (id)
            )
        """)
        
        # Tabela de documentos
        db.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                filepath TEXT NOT NULL,
                filetype TEXT NOT NULL,
                filesize INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'pending',
                error TEXT,
                metadata TEXT
            )
        """)
        
        # Tabela de extrações
        db.execute("""
            CREATE TABLE IF NOT EXISTS extractions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                field_name TEXT NOT NULL,
                field_value TEXT,
                confidence REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        """)
        
        # Tabela de configurações
        db.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT NOT NULL UNIQUE,
                value TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabela de logs
        db.execute("""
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

def run_migrations() -> bool:
    """Executa as migrações do banco de dados."""
    try:
        # Garante que o diretório existe
        db_path = get_database_path()
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        # Conecta ao banco
        db = SQLiteDatabase()
        if not db.connect():
            return False
            
        # Cria as tabelas
        if not create_tables(db):
            return False
            
        # Fecha a conexão
        db.disconnect()
        return True
        
    except Exception as e:
        print(f"Erro ao executar migrações: {str(e)}")
        return False 