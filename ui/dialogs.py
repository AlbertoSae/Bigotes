from PyQt5.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel, QScrollArea, QWidget, QCheckBox
from PyQt5.QtCore import Qt
from core.settings import cargar_config, guardar_config

class Bocadillo(QWidget):
    def __init__(self, texto, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        layout = QVBoxLayout()
        self.label = QLabel(texto)
        # El estilo se aplica desde pet_widget.py usando ui.styles
        layout.addWidget(self.label)
        self.setLayout(layout)
        self.adjustSize()

# --- LA VENTANA DINÁMICA ---
class VentanaConfig(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ajustes de Alarmas y Clima")
        self.setMinimumSize(450, 500)
        self.config = cargar_config()
        self.filas_alarmas = []
        self.init_ui()

    def init_ui(self):
        self.layout_principal = QVBoxLayout()
        
        # --- SECCIÓN CLIMA ---
        self.layout_principal.addWidget(QLabel("<b>Configuración de Clima</b>"))
        
        # Interruptor para el Modo Clima
        self.check_weather = QCheckBox("Activar Clima Real-Time")
        self.check_weather.setChecked(self.config.get("weather_enabled", True))
        self.layout_principal.addWidget(self.check_weather)
        
        self.input_api = QLineEdit(self.config.get("api_weather", ""))
        self.input_api.setPlaceholderText("Pega aquí tu API Key de OpenWeather")
        self.layout_principal.addWidget(QLabel("Clave API Clima:"))
        self.layout_principal.addWidget(self.input_api)

        self.input_ciudad = QLineEdit(self.config.get("ciudad", "Madrid"))
        self.layout_principal.addWidget(QLabel("Ciudad:"))
        self.layout_principal.addWidget(self.input_ciudad)
        
        self.layout_principal.addSpacing(10)
        
        # --- SECCIÓN ALARMAS ---
        self.layout_principal.addWidget(QLabel("<b>Gestión de Alarmas</b>"))
        info = QLabel("Formato hora: HH:MM:SS (ej: 14:30:00)")
        info.setStyleSheet("color: gray; font-size: 10px;")
        self.layout_principal.addWidget(info)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content_widget = QWidget()
        self.layout_alarmas = QVBoxLayout(content_widget)
        self.layout_alarmas.setAlignment(Qt.AlignTop)
        
        # Cargar alarmas actuales
        alarmas = self.config.get("alarmas", [])
        for alarma in alarmas:
            self.añadir_fila_alarma(alarma["hora"], alarma["mensaje"])

        scroll.setWidget(content_widget)
        self.layout_principal.addWidget(scroll)

        btn_añadir = QPushButton("+ Añadir Nueva Alarma")
        btn_añadir.clicked.connect(lambda: self.añadir_fila_alarma("00:00:00", "Nuevo aviso"))
        btn_añadir.setStyleSheet("padding: 5px; background-color: #f0f0f0;")
        self.layout_principal.addWidget(btn_añadir)
        
        # Botón Guardar
        btn_guardar = QPushButton("Guardar Todo")
        btn_guardar.clicked.connect(self.save_and_close)
        btn_guardar.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold; padding: 10px; margin-top: 10px;")
        self.layout_principal.addWidget(btn_guardar)

        self.setLayout(self.layout_principal)

    def añadir_fila_alarma(self, hora, mensaje):
        fila_layout = QHBoxLayout()
        
        input_hora = QLineEdit(hora)
        input_hora.setFixedWidth(80)
        input_msg = QLineEdit(mensaje)
        
        btn_borrar = QPushButton("X")
        btn_borrar.setFixedWidth(30)
        btn_borrar.setStyleSheet("color: red; font-weight: bold;")
        
        fila_layout.addWidget(input_hora)
        fila_layout.addWidget(input_msg)
        fila_layout.addWidget(btn_borrar)
        
        contenedor_fila = QWidget()
        contenedor_fila.setLayout(fila_layout)
        self.layout_alarmas.addWidget(contenedor_fila)
        
        registro = {"widget": contenedor_fila, "hora": input_hora, "msg": input_msg}
        self.filas_alarmas.append(registro)

        btn_borrar.clicked.connect(lambda: self.borrar_fila(registro))

    def borrar_fila(self, registro):
        registro["widget"].deleteLater()
        if registro in self.filas_alarmas:
            self.filas_alarmas.remove(registro)

    def save_and_close(self):
        nuevas_alarmas = []
        for fila in self.filas_alarmas:
            if fila["hora"].text().strip(): # Evitar guardar filas vacías
                nuevas_alarmas.append({
                    "hora": fila["hora"].text(),
                    "mensaje": fila["msg"].text()
                })
        
        datos_finales = {
            "alarmas": nuevas_alarmas,
            "nombre_mascota": self.config.get("nombre_mascota", "Bigotes"),
            "weather_enabled": self.check_weather.isChecked(), # Nuevo valor guardado
            "api_weather": self.input_api.text(),
            "ciudad": self.input_ciudad.text()
        }
        guardar_config(datos_finales)
        self.accept()