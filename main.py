import sys
from PyQt5.QtWidgets import QApplication
from ui.pet_widget import Bigotes

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Creamos a la mascota
    pet = Bigotes()
    
    # Posicionamos inicialmente
    screen = QApplication.primaryScreen().geometry()
    pet.move(screen.width()//2, screen.height() - 250)
    
    pet.show()
    
    sys.exit(app.exec_())