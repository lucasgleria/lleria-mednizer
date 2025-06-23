"""
Banco de Dados
============

Este módulo contém as classes para manipulação do banco de dados.
"""

import os
import sqlite3
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple
from datetime import datetime, timedelta

from src.config.settings import DATABASE
from src.config.paths import get_database_path

# Importa o serviço de auditoria (comentado até implementar)
from ..services.audit_service import AuditService

# Instância global do serviço de auditoria (comentado até implementar)
audit_service = AuditService()

class Database:
    """Classe base para manipulação do banco de dados."""
    
    def __init__(self):
        """Inicializa o banco de dados."""
        self.connection = None
        self.cursor = None
        self.db_path = get_database_path()
        
    def connect(self) -> bool:
        """Conecta ao banco de dados."""
        try:
            # Garante que o diretório existe
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            
            # Conecta ao banco
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
            self.cursor = self.connection.cursor()
            
            return True
            
        except Exception as e:
            print(f"Erro ao conectar ao banco de dados: {str(e)}")
            return False
            
    def disconnect(self):
        """Desconecta do banco de dados."""
        if self.connection:
            self.connection.close()
            self.connection = None
            self.cursor = None
            
    def begin_transaction(self) -> bool:
        """Inicia uma transação."""
        try:
            if not self.connection:
                return False
            self.connection.execute("BEGIN TRANSACTION")
            return True
        except Exception as e:
            print(f"Erro ao iniciar transação: {str(e)}")
            return False
            
    def commit_transaction(self) -> bool:
        """Commita uma transação."""
        try:
            if not self.connection:
                return False
            self.connection.commit()
            return True
        except Exception as e:
            print(f"Erro ao commitar transação: {str(e)}")
            return False
            
    def rollback_transaction(self) -> bool:
        """Reverte uma transação."""
        try:
            if not self.connection:
                return False
            self.connection.rollback()
            return True
        except Exception as e:
            print(f"Erro ao reverter transação: {str(e)}")
            return False
            
    def execute(self, query: str, params: tuple = ()) -> bool:
        """Executa uma query."""
        try:
            if not self.cursor:
                return False
            self.cursor.execute(query, params)
            return True
        except Exception as e:
            print(f"Erro ao executar query: {str(e)}")
            return False
            
    def fetch_one(self, query: str, params: tuple = ()) -> Optional[Dict[str, Any]]:
        """Busca um registro."""
        try:
            if not self.cursor:
                return None
            self.cursor.execute(query, params)
            row = self.cursor.fetchone()
            return dict(row) if row else None
        except Exception as e:
            print(f"Erro ao buscar registro: {str(e)}")
            return None
            
    def fetch_all(self, query: str, params: tuple = ()) -> List[Dict[str, Any]]:
        """Busca todos os registros."""
        try:
            if not self.cursor:
                return []
            self.cursor.execute(query, params)
            rows = self.cursor.fetchall()
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Erro ao buscar registros: {str(e)}")
            return []
            
    def insert(self, table: str, data: Dict[str, Any]) -> Optional[int]:
        """Insere um registro."""
        try:
            if not self.cursor:
                return None
                
            columns = ", ".join(data.keys())
            placeholders = ", ".join(["?" for _ in data])
            query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
            
            self.cursor.execute(query, tuple(data.values()))
            return self.cursor.lastrowid
            
        except Exception as e:
            print(f"Erro ao inserir registro: {str(e)}")
            return None
            
    def update(self, table: str, data: Dict[str, Any], where: str, params: tuple = ()) -> bool:
        """Atualiza registros."""
        try:
            if not self.cursor:
                return False
                
            set_clause = ", ".join([f"{k} = ?" for k in data.keys()])
            query = f"UPDATE {table} SET {set_clause} WHERE {where}"
            
            self.cursor.execute(query, tuple(data.values()) + params)
            return True
            
        except Exception as e:
            print(f"Erro ao atualizar registros: {str(e)}")
            return False
            
    def delete(self, table: str, where: str, params: tuple = ()) -> bool:
        """Remove registros."""
        try:
            if not self.cursor:
                return False
                
            query = f"DELETE FROM {table} WHERE {where}"
            self.cursor.execute(query, params)
            return True
            
        except Exception as e:
            print(f"Erro ao remover registros: {str(e)}")
            return False

def get_connection():
    """Retorna uma conexão com o banco de dados."""
    return sqlite3.connect(str(get_database_path()))

def init_database():
    """Inicializa o banco de dados."""
    os.makedirs(os.path.dirname(get_database_path()), exist_ok=True)
    
    conn = sqlite3.connect(str(get_database_path()))
    cursor = conn.cursor()
    
    # Criar tabela de produtos
    cursor.execute('''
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
    ''')

    # Criar tabela de imagens
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS imagens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        path TEXT NOT NULL,
        data_upload TEXT,
        tipo TEXT
    )
    ''')

    # Criar tabela de PDFs
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS pdfs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        path TEXT NOT NULL,
        data_upload TEXT,
        produto_id INTEGER,
        FOREIGN KEY (produto_id) REFERENCES produtos (id)
    )
    ''')

    conn.commit()
    conn.close()

def adicionar_produto(nome, registro, validade, eixo_x, eixo_z, quantidade, medida, nota_fiscal_pdf_path=None, path_imagem=None):
    """Adiciona um novo produto ao banco de dados."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Data de criação
        data_criacao = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        
        cursor.execute("""
            INSERT INTO produtos (nome, registro, validade, eixo_x, eixo_z, quantidade, medida, 
                                 nota_fiscal_pdf_path, path_imagem, data_criacao)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (nome, registro, validade, eixo_x, eixo_z, quantidade, medida, 
              nota_fiscal_pdf_path, path_imagem, data_criacao))
        
        produto_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        # Registra na auditoria
        audit_service.log_product_action(
            "create", produto_id, nome, 
            details={'registro': registro, 'validade': validade, 'posicao': f"X:{eixo_x} Z:{eixo_z}"},
            success=True
        )
        
        print(f"Produto '{nome}' adicionado com sucesso!")
        return True
        
    except Exception as e:
        print(f"Erro ao adicionar produto: {str(e)}")
        
        # Registra erro na auditoria
        audit_service.log_product_action(
            "create", 0, nome, 
            details={'error': str(e)}, success=False
        )
        
        return False

def get_produtos(nome=None, registro=None, validade=None, temperatura=None, umidade=None):
    """Retorna todos os produtos ou filtra por diversos critérios."""
    conn = sqlite3.connect(str(get_database_path()))
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    query = "SELECT * FROM produtos"
    params = []
    conditions = []
    
    if nome:
        conditions.append("nome LIKE ?")
        params.append(f"%{nome}%")
    if registro:
        conditions.append("registro LIKE ?")
        params.append(f"%{registro}%")
    if validade:
        conditions.append("validade <= ?")
        params.append(validade)
    if temperatura is not None:
        conditions.append("temperatura >= ?")
        params.append(temperatura)
    if umidade is not None:
        conditions.append("umidade >= ?")
        params.append(umidade)
    
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    
    cursor.execute(query, params)
    produtos = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    return produtos

def exibir_produtos_existentes():
    """Retorna todos os produtos existentes."""
    return get_produtos()

def localizar_produto(termo):
    """Busca produtos que contenham o termo em qualquer campo."""
    conn = sqlite3.connect(str(get_database_path()))
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    termo = f"%{termo}%"
    cursor.execute('''
        SELECT * FROM produtos
        WHERE nome LIKE ? OR registro LIKE ? OR medida LIKE ?
        ORDER BY nome
    ''', (termo, termo, termo))
    
    produtos = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return produtos

def get_product_info(nome, registro):
    """Retorna informações detalhadas de um produto específico."""
    conn = sqlite3.connect(str(get_database_path()))
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT p.*, i.path as imagem_path, pdf.path as pdf_path
        FROM produtos p
        LEFT JOIN imagens i ON p.path_imagem = i.path
        LEFT JOIN pdfs pdf ON p.nota_fiscal_pdf_path = pdf.path
        WHERE p.nome = ? AND p.registro = ?
    ''', (nome, registro))
    
    produto = cursor.fetchone()
    conn.close()
    
    return dict(produto) if produto else None

def insert_image(path_imagem, tipo='produto'):
    """Insere uma nova imagem no banco de dados."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    data_upload = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    cursor.execute('''
        INSERT INTO imagens (path, data_upload, tipo)
        VALUES (?, ?, ?)
    ''', (path_imagem, data_upload, tipo))
    
    imagem_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return imagem_id

def get_image(imagem_id):
    """Retorna informações de uma imagem específica."""
    conn = get_db_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM imagens WHERE id = ?', (imagem_id,))
    imagem = cursor.fetchone()
    
    conn.close()
    return dict(imagem) if imagem else None

def update_product_sensors(produto_id, temperatura, umidade):
    """Atualiza os sensores de um produto."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    data_atualizacao = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    cursor.execute('''
        UPDATE produtos
        SET temperatura = ?, umidade = ?, ultima_atualizacao = ?
        WHERE id = ?
    ''', (temperatura, umidade, data_atualizacao, produto_id))
    
    conn.commit()
    conn.close()

def get_products_by_validity(proximos_dias=30):
    """Retorna produtos com validade próxima."""
    conn = get_db_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    data_limite = (datetime.now() + timedelta(days=proximos_dias)).strftime("%d/%m/%Y")
    cursor.execute('''
        SELECT * FROM produtos
        WHERE validade <= ?
        ORDER BY validade
    ''', (data_limite,))
    
    produtos = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return produtos

def get_products_by_sensors(temperatura_min=None, umidade_min=None):
    """Retorna produtos com condições de temperatura/umidade fora do ideal."""
    conn = get_db_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    conditions = []
    params = []
    
    if temperatura_min is not None:
        conditions.append("temperatura >= ?")
        params.append(temperatura_min)
    if umidade_min is not None:
        conditions.append("umidade >= ?")
        params.append(umidade_min)
    
    query = "SELECT * FROM produtos"
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    
    cursor.execute(query, params)
    produtos = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return produtos

def guardar_produto(produto_id, eixo_x, eixo_z):
    """Registra que um produto foi guardado."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Obtém informações do produto
        cursor.execute("SELECT nome FROM produtos WHERE id=?", (produto_id,))
        result = cursor.fetchone()
        
        if not result:
            conn.close()
            return False
        
        produto_nome = result[0]
        data_guardada = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute("""
            UPDATE produtos 
            SET data_guardada=?, eixo_x=?, eixo_z=?
            WHERE id=?
        """, (data_guardada, eixo_x, eixo_z, produto_id))
        
        conn.commit()
        conn.close()
        
        # Registra na auditoria
        audit_service.log_product_action(
            "guard", produto_id, produto_nome,
            details={'posicao': f"X:{eixo_x} Z:{eixo_z}", 'data_guardada': data_guardada},
            success=True
        )
        
        print(f"Produto '{produto_nome}' guardado com sucesso!")
        return True
        
    except Exception as e:
        print(f"Erro ao guardar produto: {str(e)}")
        
        # Registra erro na auditoria
        audit_service.log_product_action(
            "guard", produto_id, "unknown",
            details={'error': str(e)}, success=False
        )
        
        return False

def retirar_produto(produto_id, eixo_x, eixo_z):
    """Registra que um produto foi retirado."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Obtém informações do produto
        cursor.execute("SELECT nome FROM produtos WHERE id=?", (produto_id,))
        result = cursor.fetchone()
        
        if not result:
            conn.close()
            return False
        
        produto_nome = result[0]
        data_retirada = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute("""
            UPDATE produtos 
            SET data_retirada=?, eixo_x=?, eixo_z=?
            WHERE id=?
        """, (data_retirada, eixo_x, eixo_z, produto_id))
        
        conn.commit()
        conn.close()
        
        # Registra na auditoria
        audit_service.log_product_action(
            "retire", produto_id, produto_nome,
            details={'posicao': f"X:{eixo_x} Z:{eixo_z}", 'data_retirada': data_retirada},
            success=True
        )
        
        print(f"Produto '{produto_nome}' retirado com sucesso!")
        return True
        
    except Exception as e:
        print(f"Erro ao retirar produto: {str(e)}")
        
        # Registra erro na auditoria
        audit_service.log_product_action(
            "retire", produto_id, "unknown",
            details={'error': str(e)}, success=False
        )
        
        return False

def get_produto_por_posicao(eixo_x: float, eixo_z: float) -> dict:
    """Busca produto por posição.
    
    Args:
        eixo_x: Posição X
        eixo_z: Posição Z
        
    Returns:
        dict: Dados do produto ou None se não encontrado
    """
    try:
        conn = get_db_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM produtos
            WHERE eixo_x = ? AND eixo_z = ?
        ''', (eixo_x, eixo_z))
        
        produto = cursor.fetchone()
        conn.close()
        
        return dict(produto) if produto else None
        
    except Exception as e:
        print(f"Erro ao buscar produto por posição: {str(e)}")
        return None

def get_produtos_guardados() -> list:
    """Retorna produtos atualmente guardados.
    
    Returns:
        list: Lista de produtos guardados
    """
    try:
        conn = get_db_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM produtos
            WHERE data_guardada IS NOT NULL AND data_retirada IS NULL
            ORDER BY data_guardada DESC
        ''')
        
        produtos = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return produtos
        
    except Exception as e:
        print(f"Erro ao buscar produtos guardados: {str(e)}")
        return []

def get_produtos_retirados() -> list:
    """Retorna produtos retirados recentemente.
    
    Returns:
        list: Lista de produtos retirados
    """
    try:
        conn = get_db_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM produtos
            WHERE data_retirada IS NOT NULL
            ORDER BY data_retirada DESC
        ''')
        
        produtos = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return produtos
        
    except Exception as e:
        print(f"Erro ao buscar produtos retirados: {str(e)}")
        return []

def remover_produto(produto_id):
    """Remove um produto do banco de dados."""
    try:
        # Obtém informações do produto antes de remover
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT nome FROM produtos WHERE id=?", (produto_id,))
        result = cursor.fetchone()
        
        if not result:
            conn.close()
            return False
        
        produto_nome = result[0]
        
        cursor.execute("DELETE FROM produtos WHERE id=?", (produto_id,))
        conn.commit()
        conn.close()
        
        # Registra na auditoria
        audit_service.log_product_action(
            "delete", produto_id, produto_nome,
            success=True
        )
        
        print(f"Produto '{produto_nome}' removido com sucesso!")
        return True
        
    except Exception as e:
        print(f"Erro ao remover produto: {str(e)}")
        
        # Registra erro na auditoria
        audit_service.log_product_action(
            "delete", produto_id, "unknown",
            details={'error': str(e)}, success=False
        )
        
        return False

def get_db_connection():
    """Retorna uma conexão com o banco de dados."""
    return sqlite3.connect(str(get_database_path()))

def atualizar_produto(produto_id, nome, registro, validade, eixo_x, eixo_z, quantidade, medida, nota_fiscal_pdf_path=None, path_imagem=None):
    """Atualiza um produto existente."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE produtos 
            SET nome=?, registro=?, validade=?, eixo_x=?, eixo_z=?, quantidade=?, medida=?, 
                nota_fiscal_pdf_path=?, path_imagem=?
            WHERE id=?
        """, (nome, registro, validade, eixo_x, eixo_z, quantidade, medida, 
              nota_fiscal_pdf_path, path_imagem, produto_id))
        
        conn.commit()
        conn.close()
        
        # Registra na auditoria
        audit_service.log_product_action(
            "update", produto_id, nome,
            details={'registro': registro, 'validade': validade, 'posicao': f"X:{eixo_x} Z:{eixo_z}"},
            success=True
        )
        
        print(f"Produto '{nome}' atualizado com sucesso!")
        return True
        
    except Exception as e:
        print(f"Erro ao atualizar produto: {str(e)}")
        
        # Registra erro na auditoria
        audit_service.log_product_action(
            "update", produto_id, nome,
            details={'error': str(e)}, success=False
        )
        
        return False 