import os
from datetime import datetime
from PyQt5.QtWidgets import QLabel, QMenu, QApplication
from PyQt5.QtGui import QPixmap, QTransform
from PyQt5.QtCore import Qt, QTimer, QPoint

from core.settings import cargar_config
from core.engine import PetEngine
from ui.dialogs import Bocadillo, VentanaConfig
from ui.styles import MENU_STYLE, BOCADILLO_STYLE

class Bigotes(QLabel):
    def __init__(self):
        super().__init__()
        # --- CONFIGURACIÓN DE TAMAÑO ---
        self.pet_size = 128  
        
        # Configuración visual básica
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # Estado y Configuración
        self.config = cargar_config()
        self.engine = PetEngine(self.config)  # <<< NUEVO: instancia del engine
        self.clima_actual = "sun"
        
        # ---ACTIVACIÓN DE CLIMA ---
        if self.config.get("weather_enabled", True):
            QTimer.singleShot(100, self.actualizar_clima)

        self.dragging = False
        self.offset = QPoint()
        self.slow_anim_counter = 0
        self.lock_interaction = False
        self.dx = 2 
        self.bocadillo_actual = None

        screen = QApplication.primaryScreen().geometry()
        self.screen_w = screen.width()

        # Carga de animaciones
        self.animations = {
            "walk": self.load_images("assets/walk/right"),
            "play": self.load_images("assets/play"),
            "stand": self.load_images("assets/stand"),
            "sleep": self.load_images("assets/sleep")
        }

        self.state = "stand" 
        self.current_sprites = self.animations[self.state]
        self.sprite_index = 0
        self.update_appearance()
        self.setup_timers()

    # ---------------- TIMERS ----------------
    def setup_timers(self):
        self.anim_timer = QTimer()
        self.anim_timer.timeout.connect(self.animate)
        self.anim_timer.start(180) #Cambio de fotogramas

        self.move_timer = QTimer()
        self.move_timer.timeout.connect(self.update_physics)
        self.move_timer.start(30) #Desplazamiento por la pantalla

        self.idle_timer = QTimer()
        self.idle_timer.setSingleShot(True)
        self.idle_timer.timeout.connect(self.go_to_sleep)
        self.idle_timer.start(60000) #Tiempo para quedarse dormido.

        self.auto_stand_timer = QTimer()
        self.auto_stand_timer.setSingleShot(True)
        self.auto_stand_timer.timeout.connect(lambda: self.set_state("stand"))  #Dejar de caminar o jugar para quedarse quieto.

        self.clock_timer = QTimer()
        self.clock_timer.timeout.connect(self.check_alarms)
        self.clock_timer.start(1000) #Comprobación de alarmas.

    # ---------------- CARGA DE IMÁGENES ----------------
    def load_images(self, path):
        images = []
        if os.path.exists(path):
            files = sorted([f for f in os.listdir(path) if f.endswith('.png')])
            for file in files:
                pixmap = QPixmap(os.path.join(path, file))
                scaled = pixmap.scaled(self.pet_size, self.pet_size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                images.append(scaled)
        return images

    # ---------------- ALARMAS ----------------
    def check_alarms(self):
        ahora = datetime.now().strftime("%H:%M:%S")
        mensaje = self.engine.check_alarm(ahora)  # <<< USO DE LA INSTANCIA
        if mensaje:
            self.mostrar_mensaje(mensaje)

    # ---------------- CONFIGURACIÓN ----------------
    def abrir_configuracion(self):
        ventana = VentanaConfig(self)
        if ventana.exec_(): 
            self.config = cargar_config()
            self.engine = PetEngine(self.config)  # <<< ACTUALIZAR INSTANCIA CON NUEVA CONFIG
            if self.config.get("weather_enabled", True):
                self.actualizar_clima()
            else:
                self.animations["stand"] = self.load_images("assets/stand")
                self.clima_actual = "sun"
                if self.state == "stand":
                    self.current_sprites = self.animations["stand"]
                    self.sprite_index = 0
                    self.update_appearance()
            print("Configuración actualizada y aplicada")

    # ---------------- MENU CONTEXTUAL ----------------
    def contextMenuEvent(self, event):
        menu = QMenu(self)
        menu.setStyleSheet(MENU_STYLE)
        accion_config = menu.addAction("⚙️ Configuración")
        accion_config.triggered.connect(self.abrir_configuracion)
        menu.addSeparator()
        accion_salir = menu.addAction("❌ Cerrar Bigotes")
        accion_salir.triggered.connect(QApplication.instance().quit)
        menu.exec_(event.globalPos())

    # ---------------- MENSAJES ----------------
    def mostrar_mensaje(self, texto):
        if self.state == "sleep": self.set_state("stand")
        if self.bocadillo_actual: self.bocadillo_actual.close()
        
        self.bocadillo_actual = Bocadillo(texto)
        self.bocadillo_actual.label.setStyleSheet(BOCADILLO_STYLE)
        self.bocadillo_actual.move(self.x(), self.y() - 60)
        self.bocadillo_actual.show()
        QTimer.singleShot(10000, self.bocadillo_actual.close)

    # ---------------- FÍSICA ----------------
    def update_physics(self):
        if self.state == "walk" and not self.dragging:
            self.dx = self.engine.update_movement(self.x(), self.width(), self.screen_w, self.dx)  # <<< INSTANCIA
            self.move(self.x() + self.dx, self.y())

    # ---------------- ANIMACIÓN ----------------
    def update_appearance(self):
        if not self.current_sprites: return
        pixmap = self.current_sprites[self.sprite_index]
        if self.dx < 0: pixmap = pixmap.transformed(QTransform().scale(-1, 1))
        self.setPixmap(pixmap)
        self.resize(pixmap.size())
        if self.bocadillo_actual and self.bocadillo_actual.isVisible():
            self.bocadillo_actual.move(self.x(), self.y() - 60)

    def animate(self):
        if not self.current_sprites: return
        if self.state == "stand":
            self.slow_anim_counter += 1
            if self.slow_anim_counter < 150: return
            self.slow_anim_counter = 0
        elif self.state == "sleep":
            self.slow_anim_counter += 1
            if self.slow_anim_counter < 100: return
            self.slow_anim_counter = 0
        self.sprite_index = (self.sprite_index + 1) % len(self.current_sprites)
        self.update_appearance()

    def go_to_sleep(self): self.set_state("sleep")
    def unlock_after_sleep(self):
        self.lock_interaction = False
        self.idle_timer.start(60000)

    def set_state(self, new_state):
        if self.state != new_state:
            self.state = new_state
            self.current_sprites = self.animations[new_state]
            self.sprite_index = 0
            self.slow_anim_counter = 0
            self.update_appearance()
            if new_state in ["walk", "play"]: self.auto_stand_timer.start(30000)
            else: self.auto_stand_timer.stop()
            if new_state != "sleep" and not self.lock_interaction: self.idle_timer.start(60000)

    # ---------------- INTERACCIÓN ----------------
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.dragging = True
            self.offset = event.pos()
            if not (event.modifiers() & Qt.ControlModifier):
                if self.lock_interaction: return
                if self.state == "sleep":
                    self.set_state("stand")
                    self.lock_interaction = True
                    QTimer.singleShot(10000, self.unlock_after_sleep)
                elif self.state == "stand": self.set_state("walk")
                elif self.state == "walk": self.set_state("play")
                elif self.state == "play": self.set_state("walk")
            self.idle_timer.start(60000)
            event.accept()

    def mouseMoveEvent(self, event):
        if self.dragging and event.buttons() & Qt.LeftButton:
            self.move(event.globalPos() - self.offset)
            event.accept()

    def mouseReleaseEvent(self, event):
        self.dragging = False
        event.accept()

    # ---------------- CLIMA ----------------
    def actualizar_clima(self):
        if not self.config.get("weather_enabled", True):
            self.cambiar_a_imagen_clima("stand")
            return

        nuevo_clima = self.engine.get_weather_state()  # <<< INSTANCIA
        self.cambiar_a_imagen_clima(nuevo_clima)
        QTimer.singleShot(1800000, self.actualizar_clima)

    def cambiar_a_imagen_clima(self, nombre_imagen):
        if nombre_imagen != self.clima_actual:
            self.clima_actual = nombre_imagen
            ruta = f"assets/weather/{self.clima_actual}.png"
            if os.path.exists(ruta):
                pixmap = QPixmap(ruta).scaled(self.pet_size, self.pet_size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.animations["stand"] = [pixmap]
                if self.state == "stand":
                    self.current_sprites = self.animations["stand"]
                    self.sprite_index = 0
                    self.update_appearance()
