import os
import json
from pathlib import Path

class ConfigService:
    """Serviço para gerenciar configurações da aplicação."""
    
    def __init__(self):
        """Inicializa o serviço."""
        self.config_dir = Path.home() / ".mednizer"
        self.config_file = self.config_dir / "config.json"
        self.default_config = {
            "serial_ports": [],
            "current_port": "",
            "baud_rate": 9600,
            "ocr_language": "pt",
            "ocr_confidence": 80,
            "export_path": str(Path.home() / "Documents" / "Mednizer"),
            "export_format": "CSV"
        }
        
    def load_config(self):
        """Carrega as configurações do arquivo."""
        try:
            # Cria o diretório se não existir
            self.config_dir.mkdir(parents=True, exist_ok=True)
            
            # Carrega o arquivo se existir
            if self.config_file.exists():
                with open(self.config_file, "r", encoding="utf-8") as f:
                    config = json.load(f)
                    
                # Atualiza com valores padrão para chaves faltantes
                for key, value in self.default_config.items():
                    if key not in config:
                        config[key] = value
                        
                return config
                
            # Cria arquivo com configurações padrão
            self.save_config(self.default_config)
            return self.default_config
            
        except Exception as e:
            print(f"Erro ao carregar configurações: {str(e)}")
            return self.default_config
            
    def save_config(self, config):
        """Salva as configurações no arquivo."""
        try:
            # Cria o diretório se não existir
            self.config_dir.mkdir(parents=True, exist_ok=True)
            
            # Salva o arquivo
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(config, f, indent=4)
                
            return True
            
        except Exception as e:
            print(f"Erro ao salvar configurações: {str(e)}")
            return False
            
    def get_config(self, key, default=None):
        """Retorna o valor de uma configuração específica."""
        config = self.load_config()
        return config.get(key, default)
        
    def set_config(self, key, value):
        """Define o valor de uma configuração específica."""
        config = self.load_config()
        config[key] = value
        return self.save_config(config)
        
    def reset_config(self):
        """Reseta as configurações para os valores padrão."""
        return self.save_config(self.default_config) 