"""
Widget de Monitoramento Arduino
==============================

Este módulo contém o widget para monitoramento em tempo real do Arduino.
"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QGroupBox, QGridLayout
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QPalette, QColor
from ..styles import Styles

class ArduinoMonitorWidget(QWidget):
    """Widget para monitoramento do Arduino."""
    
    def __init__(self, parent=None):
        """Inicializa o widget."""
        super().__init__(parent)
        self.setup_ui()
        self.setup_timer()
        
    def setup_ui(self):
        """Configura a interface do widget."""
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Grupo de Temperatura e Umidade
        temp_hum_group = QGroupBox("Temperatura e Umidade")
        temp_hum_layout = QGridLayout()
        
        self.temp_label = QLabel("Temperatura: --°C")
        self.hum_label = QLabel("Umidade: --%")
        
        temp_hum_layout.addWidget(self.temp_label, 0, 0)
        temp_hum_layout.addWidget(self.hum_label, 0, 1)
        temp_hum_group.setLayout(temp_hum_layout)
        
        # Grupo de Posição
        position_group = QGroupBox("Posição (mm)")
        position_layout = QGridLayout()
        
        self.pos_x_label = QLabel("X: 0.00")
        self.pos_y_label = QLabel("Y: 0.00")
        self.pos_z_label = QLabel("Z: 0.00")
        
        position_layout.addWidget(self.pos_x_label, 0, 0)
        position_layout.addWidget(self.pos_y_label, 0, 1)
        position_layout.addWidget(self.pos_z_label, 0, 2)
        position_group.setLayout(position_layout)
        
        # Grupo de Velocidade
        velocity_group = QGroupBox("Velocidade (mm/min)")
        velocity_layout = QGridLayout()
        
        self.vel_x_label = QLabel("VX: 0.00")
        self.vel_y_label = QLabel("VY: 0.00")
        self.vel_z_label = QLabel("VZ: 0.00")
        
        velocity_layout.addWidget(self.vel_x_label, 0, 0)
        velocity_layout.addWidget(self.vel_y_label, 0, 1)
        velocity_layout.addWidget(self.vel_z_label, 0, 2)
        velocity_group.setLayout(velocity_layout)
        
        # Grupo de Aceleração
        acceleration_group = QGroupBox("Aceleração (mm/s²)")
        acceleration_layout = QGridLayout()
        
        self.acc_x_label = QLabel("AX: 0.00")
        self.acc_y_label = QLabel("AY: 0.00")
        self.acc_z_label = QLabel("AZ: 0.00")
        
        acceleration_layout.addWidget(self.acc_x_label, 0, 0)
        acceleration_layout.addWidget(self.acc_y_label, 0, 1)
        acceleration_layout.addWidget(self.acc_z_label, 0, 2)
        acceleration_group.setLayout(acceleration_layout)
        
        # Status de Conexão
        self.status_label = QLabel("Status: Desconectado")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")
        
        # Adiciona todos os grupos ao layout principal
        layout.addWidget(temp_hum_group)
        layout.addWidget(position_group)
        layout.addWidget(velocity_group)
        layout.addWidget(acceleration_group)
        layout.addWidget(self.status_label)
        layout.addStretch()
        
        self.setLayout(layout)
        self.apply_styles()
        
    def setup_timer(self):
        """Configura o timer para atualização."""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_display)
        self.update_timer.start(1000)  # Atualiza a cada 1 segundo
        
    def apply_styles(self):
        """Aplica estilos ao widget."""
        self.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #BDBDBD;
                border-radius: 5px;
                margin-top: 1ex;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QLabel {
                font-size: 12px;
                padding: 5px;
                background-color: #F5F5F5;
                border: 1px solid #E0E0E0;
                border-radius: 3px;
            }
        """)
        
    def update_display(self):
        """Atualiza a exibição dos dados."""
        # Esta função será chamada pelo timer
        # Os dados reais virão do SerialService
        pass
        
    def update_temperature_humidity(self, temperature: float, humidity: float):
        """Atualiza dados de temperatura e umidade."""
        if temperature is not None:
            self.temp_label.setText(f"Temperatura: {temperature:.1f}°C")
        if humidity is not None:
            self.hum_label.setText(f"Umidade: {humidity:.1f}%")
            
    def update_position(self, x: float, y: float, z: float):
        """Atualiza dados de posição."""
        self.pos_x_label.setText(f"X: {x:.2f}")
        self.pos_y_label.setText(f"Y: {y:.2f}")
        self.pos_z_label.setText(f"Z: {z:.2f}")
        
    def update_velocity(self, x: float, y: float, z: float):
        """Atualiza dados de velocidade."""
        self.vel_x_label.setText(f"VX: {x:.2f}")
        self.vel_y_label.setText(f"VY: {y:.2f}")
        self.vel_z_label.setText(f"VZ: {z:.2f}")
        
    def update_acceleration(self, x: float, y: float, z: float):
        """Atualiza dados de aceleração."""
        self.acc_x_label.setText(f"AX: {x:.2f}")
        self.acc_y_label.setText(f"AY: {y:.2f}")
        self.acc_z_label.setText(f"AZ: {z:.2f}")
        
    def set_connection_status(self, connected: bool):
        """Define o status de conexão."""
        if connected:
            self.status_label.setText("Status: Conectado")
            self.status_label.setStyleSheet("color: green; font-weight: bold;")
        else:
            self.status_label.setText("Status: Desconectado")
            self.status_label.setStyleSheet("color: red; font-weight: bold;")
            
    def update_all_data(self, data: dict):
        """Atualiza todos os dados de uma vez."""
        if 'temperature' in data and 'humidity' in data:
            self.update_temperature_humidity(data['temperature'], data['humidity'])
            
        if 'position' in data:
            pos = data['position']
            self.update_position(pos['x'], pos['y'], pos['z'])
            
        if 'velocity' in data:
            vel = data['velocity']
            self.update_velocity(vel['x'], vel['y'], vel['z'])
            
        if 'acceleration' in data:
            acc = data['acceleration']
            self.update_acceleration(acc['x'], acc['y'], acc['z']) 