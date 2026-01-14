============================================================
           BIGOTES: TU MASCOTA DINÁMICA DE ESCRITORIO
============================================================

1. INSTALACIÓN
------------------------------------------------------------
Asegúrate de tener instalada la librería gráfica:
py -m pip install PyQt5


2. CÓMO EJECUTAR
------------------------------------------------------------
Ejecuta el archivo principal:
py main.py


3. NOVEDAD: ¡ALARMAS INFINITAS!
------------------------------------------------------------
Ahora Bigotes es totalmente personalizable. A través del
menú de CONFIGURACIÓN (Clic derecho sobre el gato) puedes:

- AÑADIR (+): Crea todas las alarmas que quieras. No hay límite.
- PERSONALIZAR: Tú eliges qué dice el gato en cada alarma.
- BORRAR (X): Elimina las alarmas que ya no necesites.
- FORMATO: Recuerda usar siempre el formato HH:MM:SS 
  (Ejemplo: 15:00:00 para las tres de la tarde).


4. CONTROLES DEL GATO
------------------------------------------------------------
- CLIC IZQUIERDO: Cambia su estado (Quieto / Caminar / Jugar).
- CLIC DERECHO: Abre el menú de Ajustes o Cerrar.
- ARRASTRAR: Mueve al gato por la pantalla.
  *CONSEJO: Si mantienes CTRL pulsado mientras lo mueves,
   no interrumpirás lo que esté haciendo (útil si duerme).


5. ARRANCAR CON WINDOWS (MODO SILENCIOSO)
------------------------------------------------------------
Para que Bigotes te acompañe siempre desde que enciendes el PC:

PASO 1: Crea un archivo 'lanzar_bigotes.bat' con esto:
@echo off
cd /d "%~dp0"
start "" pythonw main.py

PASO 2:
1. Clic derecho en el .bat -> Crear acceso directo.
2. Pulsa Win+R, escribe 'shell:startup' y pulsa Enter.
3. Pega el acceso directo dentro de esa carpeta.


6. ESTRUCTURA INTERNA (MODULAR)
------------------------------------------------------------
/BigotesApp
  |-- main.py             (El motor de arranque)
  |-- config_bigotes.json (Aquí se guardan tus alarmas infinitas)
  |-- /core               (La inteligencia y persistencia)
  |-- /ui                 (Las ventanas y el aspecto visual)
  |-- /assets             (Tus carpetas de animaciones PNG)

------------------------------------------------------------
¡Disfruta de la compañía de Bigotes!
============================================================