import os
import logging
from pathlib import Path
from datetime import datetime

class LogService:
    """Serviço para gerenciar logs da aplicação."""
    
    def __init__(self):
        """Inicializa o serviço."""
        self.log_dir = Path.home() / ".mednizer" / "logs"
        self.log_file = self.log_dir / f"mednizer_{datetime.now().strftime('%Y%m%d')}.log"
        
        # Configura o logger
        self.logger = logging.getLogger("mednizer")
        self.logger.setLevel(logging.DEBUG)
        
        # Cria o diretório se não existir
        self.log_dir.mkdir(parents=True, exist_ok=True)
        
        # Configura o handler de arquivo
        file_handler = logging.FileHandler(
            self.log_file,
            encoding="utf-8"
        )
        file_handler.setLevel(logging.DEBUG)
        
        # Configura o formato
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        file_handler.setFormatter(formatter)
        
        # Adiciona o handler
        self.logger.addHandler(file_handler)
        
    def debug(self, message):
        """Registra uma mensagem de debug."""
        self.logger.debug(message)
        
    def info(self, message):
        """Registra uma mensagem informativa."""
        self.logger.info(message)
        
    def warning(self, message):
        """Registra um aviso."""
        self.logger.warning(message)
        
    def error(self, message):
        """Registra um erro."""
        self.logger.error(message)
        
    def critical(self, message):
        """Registra um erro crítico."""
        self.logger.critical(message)
        
    def get_log_content(self, days=7):
        """Retorna o conteúdo dos logs dos últimos dias."""
        logs = []
        
        try:
            # Lista os arquivos de log
            log_files = sorted(
                self.log_dir.glob("mednizer_*.log"),
                key=lambda x: x.stat().st_mtime,
                reverse=True
            )[:days]
            
            # Lê o conteúdo
            for log_file in log_files:
                with open(log_file, "r", encoding="utf-8") as f:
                    logs.append(f.read())
                    
            return "\n".join(logs)
            
        except Exception as e:
            self.error(f"Erro ao ler logs: {str(e)}")
            return ""
            
    def clear_logs(self, days=30):
        """Remove logs antigos."""
        try:
            # Lista os arquivos de log
            log_files = sorted(
                self.log_dir.glob("mednizer_*.log"),
                key=lambda x: x.stat().st_mtime
            )
            
            # Remove os mais antigos
            for log_file in log_files[:-days]:
                log_file.unlink()
                
            return True
            
        except Exception as e:
            self.error(f"Erro ao limpar logs: {str(e)}")
            return False 