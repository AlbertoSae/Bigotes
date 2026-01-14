# Estilos CSS para los componentes de la interfaz

BOCADILLO_STYLE = """
    background-color: white; 
    border: 2px solid black; 
    border-radius: 10px; 
    padding: 10px; 
    font-weight: bold; 
    color: black;
"""

MENU_STYLE = """
    QMenu {
        background-color: white; 
        color: black; 
        border: 1px solid gray;
    }
    QMenu::item:selected {
        background-color: #e0e0e0;
        color: black;
    }
"""

CONFIG_WINDOW_STYLE = """
    QDialog {
        background-color: #f0f0f0;
    }
    QLineEdit {
        padding: 5px;
        border: 1px solid #ccc;
        border-radius: 4px;
    }
    QPushButton {
        background-color: #4CAF50;
        color: white;
        padding: 8px;
        border-radius: 4px;
        font-weight: bold;
    }
    QPushButton:hover {
        background-color: #45a049;
    }
"""