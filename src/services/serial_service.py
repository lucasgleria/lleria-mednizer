"""
Serviço de Comunicação Serial
============================

Este módulo contém o serviço responsável pela comunicação com o Arduino.
"""

import serial
import serial.tools.list_ports
import threading
import time
import re
from typing import Optional, Dict, Any, Callable
from pathlib import Path
from ..utils.logger import get_logger
from .audit_service import AuditService

logger = get_logger(__name__)

class SerialService:
    """Serviço de comunicação serial com Arduino."""
    
    def __init__(self):
        """Inicializa o serviço."""
        self.serial_port = None
        self.current_port = None
        self.current_baud_rate = None
        self.serial_thread = None
        self.serial_thread_running = False
        self.serial_thread_stop_event = threading.Event()
        
        # Dados de monitoramento
        self.temperature = None
        self.humidity = None
        self.position_x = 0
        self.position_y = 0
        self.position_z = 0
        self.velocity_x = 0
        self.velocity_y = 0
        self.velocity_z = 0
        self.acceleration_x = 0
        self.acceleration_y = 0
        self.acceleration_z = 0
        
        # Callbacks para atualização da interface
        self.on_data_received = None
        self.on_error = None
        
        # Lock para acesso seguro aos dados
        self.data_lock = threading.Lock()
        
        # Novas variáveis
        self.serial_connection = None
        self.is_monitoring = False
        self.monitor_thread = None
        self.current_data = {}
        self.data_callbacks = []
        self.audit_service = AuditService()
        
        # Configurações padrão
        self.port = "COM3"
        self.baudrate = 9600
        self.timeout = 1
        
    def initialize(self) -> bool:
        """Inicializa o serviço serial."""
        try:
            logger.info("Inicializando serviço serial")
            return True
        except Exception as e:
            logger.error(f"Erro ao inicializar serviço serial: {str(e)}")
            return False
            
    def finalize(self) -> bool:
        """Finaliza o serviço serial."""
        try:
            self.stop_monitoring()
            if self.serial_port and self.serial_port.is_open:
                self.serial_port.close()
            logger.info("Serviço serial finalizado")
            return True
        except Exception as e:
            logger.error(f"Erro ao finalizar serviço serial: {str(e)}")
            return False
    
    def get_available_ports(self) -> list:
        """Retorna as portas COM disponíveis."""
        try:
            ports = list(serial.tools.list_ports.comports())
            return [port.device for port in ports]
        except Exception as e:
            logger.error(f"Erro ao obter portas: {str(e)}")
            return []
    
    def get_baud_rates(self) -> list:
        """Retorna as taxas de banda disponíveis."""
        return ['300', '1200', '2400', '4800', '9600', '19200', 
                '38400', '57600', '74880', '115200', '230400', '250000', '500000']
    
    def connect(self, port: str = None, baudrate: int = None) -> bool:
        """Conecta ao Arduino."""
        try:
            if port:
                self.port = port
            if baudrate:
                self.baudrate = baudrate
                
            self.serial_connection = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=self.timeout
            )
            
            # Registra na auditoria
            self.audit_service.log_arduino_action(
                "connect", f"CONNECT {self.port} {self.baudrate}", success=True
            )
            
            logger.info(f"Conectado ao Arduino na porta {self.port}")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao conectar ao Arduino: {str(e)}")
            
            # Registra erro na auditoria
            self.audit_service.log_arduino_action(
                "connect", f"CONNECT {self.port} {self.baudrate}", success=False
            )
            
            return False
    
    def disconnect(self) -> bool:
        """Desconecta do Arduino."""
        try:
            if self.serial_connection and self.serial_connection.is_open:
                self.serial_connection.close()
                
            # Registra na auditoria
            self.audit_service.log_arduino_action(
                "disconnect", "DISCONNECT", success=True
            )
            
            logger.info("Desconectado do Arduino")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao desconectar do Arduino: {str(e)}")
            
            # Registra erro na auditoria
            self.audit_service.log_arduino_action(
                "disconnect", "DISCONNECT", success=False
            )
            
            return False
    
    def get_current_port(self) -> tuple:
        """Retorna a porta e baud rate atuais."""
        return (self.current_port, self.current_baud_rate)
    
    def clear_serial_input(self) -> None:
        """Limpa o buffer de entrada serial."""
        if self.serial_port and self.serial_port.is_open:
            while self.serial_port.in_waiting:
                self.serial_port.read(self.serial_port.in_waiting)
    
    def send_command(self, command: str) -> bool:
        """Envia comando para o Arduino."""
        try:
            if not self.is_connected():
                logger.error("Arduino não está conectado")
                return False
            
            # Envia o comando
            self.serial_connection.write(f"{command}\n".encode())
            
            # Registra na auditoria
            self.audit_service.log_arduino_action(
                "command", command, success=True
            )
            
            logger.info(f"Comando enviado: {command}")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao enviar comando: {str(e)}")
            
            # Registra erro na auditoria
            self.audit_service.log_arduino_action(
                "command", command, success=False
            )
            
            return False
    
    def calibrate(self) -> bool:
        """Executa calibração do sistema."""
        try:
            command = "G28 Y\nG28 Z\nG28 X\n"
            return self.send_command(command)
        except Exception as e:
            logger.error(f"Erro na calibração: {str(e)}")
            return False
    
    def cancel_operation(self) -> bool:
        """Cancela operação atual."""
        try:
            command = "M112\n"
            return self.send_command(command)
        except Exception as e:
            logger.error(f"Erro ao cancelar operação: {str(e)}")
            return False
    
    def guardar_produto(self, eixo_x: float, eixo_z: float) -> bool:
        """Comando para guardar produto."""
        command = f"GUARDAR {eixo_x} {eixo_z}"
        success = self.send_command(command)
        
        if success:
            # Registra ação específica de guardar
            self.audit_service.log_arduino_action(
                "guard", command, 
                position={'x': eixo_x, 'y': 0, 'z': eixo_z}, 
                success=True
            )
        
        return success
    
    def retirar_produto(self, eixo_x: float, eixo_z: float) -> bool:
        """Comando para retirar produto."""
        command = f"RETIRAR {eixo_x} {eixo_z}"
        success = self.send_command(command)
        
        if success:
            # Registra ação específica de retirar
            self.audit_service.log_arduino_action(
                "retire", command, 
                position={'x': eixo_x, 'y': 0, 'z': eixo_z}, 
                success=True
            )
        
        return success
    
    def move_to_position(self, x: float = None, y: float = None, z: float = None) -> bool:
        """Move para posição específica.
        
        Args:
            x: Posição X
            y: Posição Y  
            z: Posição Z
            
        Returns:
            bool: True se comando enviado com sucesso
        """
        try:
            command = "G0"
            if x is not None:
                command += f" X{x}"
            if y is not None:
                command += f" Y{y}"
            if z is not None:
                command += f" Z{z}"
            
            return self.send_command(command)
        except Exception as e:
            logger.error(f"Erro ao mover para posição: {str(e)}")
            return False
    
    def set_speed(self, speed: float) -> bool:
        """Define velocidade de movimento.
        
        Args:
            speed: Velocidade em mm/min
            
        Returns:
            bool: True se comando enviado com sucesso
        """
        try:
            command = f"G1 F{speed}\n"
            return self.send_command(command)
        except Exception as e:
            logger.error(f"Erro ao definir velocidade: {str(e)}")
            return False
    
    def start_monitoring(self) -> bool:
        """Inicia o monitoramento serial."""
        try:
            if not self.serial_port or not self.serial_port.is_open:
                raise Exception("Porta serial não está aberta")
            
            if self.serial_thread and self.serial_thread.is_alive():
                logger.warning("Thread de monitoramento já está rodando")
                return True
            
            self.serial_thread_stop_event.clear()
            self.serial_thread_running = True
            self.serial_thread = threading.Thread(target=self._serial_thread_func)
            self.serial_thread.daemon = True
            self.serial_thread.start()
            
            logger.info("Monitoramento serial iniciado")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao iniciar monitoramento: {str(e)}")
            return False
    
    def stop_monitoring(self) -> bool:
        """Para o monitoramento serial."""
        try:
            self.serial_thread_running = False
            self.serial_thread_stop_event.set()
            
            if self.serial_thread and self.serial_thread.is_alive():
                self.serial_thread.join(timeout=2)
            
            logger.info("Monitoramento serial parado")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao parar monitoramento: {str(e)}")
            return False
    
    def _serial_thread_func(self):
        """Função da thread de monitoramento serial."""
        while self.serial_thread_running and not self.serial_thread_stop_event.is_set():
            try:
                if self.serial_port and self.serial_port.is_open:
                    if self.serial_port.in_waiting:
                        data = self.serial_port.readline().decode('utf-8').strip()
                        if data:
                            self._process_serial_data(data)
                else:
                    time.sleep(1)
                    
            except Exception as e:
                logger.error(f"Erro na thread serial: {str(e)}")
                time.sleep(1)
    
    def _process_serial_data(self, data: str):
        """Processa dados recebidos do serial."""
        try:
            # Processa dados de temperatura e umidade
            if 'T:' in data and 'H:' in data:
                temp_match = re.search(r'T:(\d+\.?\d*)', data)
                hum_match = re.search(r'H:(\d+\.?\d*)', data)
                
                if temp_match and hum_match:
                    with self.data_lock:
                        self.temperature = float(temp_match.group(1))
                        self.humidity = float(hum_match.group(1))
                    
                    if self.on_data_received:
                        self.on_data_received('temperature_humidity', {
                            'temperature': self.temperature,
                            'humidity': self.humidity
                        })
            
            # Processa dados de posição
            elif 'X:' in data and 'Y:' in data and 'Z:' in data:
                pos_match = re.search(r'X:([-\d.]+)\s+Y:([-\d.]+)\s+Z:([-\d.]+)', data)
                if pos_match:
                    with self.data_lock:
                        self.position_x = float(pos_match.group(1))
                        self.position_y = float(pos_match.group(2))
                        self.position_z = float(pos_match.group(3))
                    
                    if self.on_data_received:
                        self.on_data_received('position', {
                            'x': self.position_x,
                            'y': self.position_y,
                            'z': self.position_z
                        })
            
            # Processa dados de velocidade
            elif 'VX:' in data and 'VY:' in data and 'VZ:' in data:
                vel_match = re.search(r'VX:([-\d.]+)\s+VY:([-\d.]+)\s+VZ:([-\d.]+)', data)
                if vel_match:
                    with self.data_lock:
                        self.velocity_x = float(vel_match.group(1))
                        self.velocity_y = float(vel_match.group(2))
                        self.velocity_z = float(vel_match.group(3))
                    
                    if self.on_data_received:
                        self.on_data_received('velocity', {
                            'x': self.velocity_x,
                            'y': self.velocity_y,
                            'z': self.velocity_z
                        })
            
            # Processa dados de aceleração
            elif 'AX:' in data and 'AY:' in data and 'AZ:' in data:
                acc_match = re.search(r'AX:([-\d.]+)\s+AY:([-\d.]+)\s+AZ:([-\d.]+)', data)
                if acc_match:
                    with self.data_lock:
                        self.acceleration_x = float(acc_match.group(1))
                        self.acceleration_y = float(acc_match.group(2))
                        self.acceleration_z = float(acc_match.group(3))
                    
                    if self.on_data_received:
                        self.on_data_received('acceleration', {
                            'x': self.acceleration_x,
                            'y': self.acceleration_y,
                            'z': self.acceleration_z
                        })
            
            # Log de outros dados
            else:
                logger.debug(f"Dados recebidos: {data}")
                
        except Exception as e:
            logger.error(f"Erro ao processar dados: {str(e)}")
    
    def get_current_data(self) -> Dict[str, Any]:
        """Retorna os dados atuais do sistema."""
        with self.data_lock:
            return {
                'temperature': self.temperature,
                'humidity': self.humidity,
                'position': {
                    'x': self.position_x,
                    'y': self.position_y,
                    'z': self.position_z
                },
                'velocity': {
                    'x': self.velocity_x,
                    'y': self.velocity_y,
                    'z': self.velocity_z
                },
                'acceleration': {
                    'x': self.acceleration_x,
                    'y': self.acceleration_y,
                    'z': self.acceleration_z
                }
            }
    
    def set_data_callback(self, callback: Callable):
        """Define callback para receber dados."""
        self.on_data_received = callback
    
    def set_error_callback(self, callback: Callable):
        """Define callback para erros."""
        self.on_error = callback
    
    def is_connected(self) -> bool:
        """Verifica se o Arduino está conectado."""
        return self.serial_connection and self.serial_connection.is_open
    
    def is_monitoring(self) -> bool:
        return self.is_monitoring 