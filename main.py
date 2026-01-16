import sys
from PyQt5.QtWidgets import QApplication
from ui.pet_widget import Bigotes

pet = None  # <<< referencia global

def main():
    global pet
    app = QApplication(sys.argv)

    pet = Bigotes()
    
    # Posicionamos inicialmente
    screen = QApplication.primaryScreen().geometry()
    pet.move(screen.width()//2, screen.height() - 250)
    
    pet.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
