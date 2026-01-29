# BIGOTES: TU MASCOTA DE ESCRITORIO
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15-green)


## 1. REQUISITOS PREVIOS e INSTALACIÓN

Para que Bigotes funcione, necesitas tener instalado:

- PYTHON: Descárgalo de https://www.python.org/ (IMPORTANTE:
  Marca la casilla "Add Python to PATH" al instalar).

- LIBRERÍAS: Abre una terminal en la carpeta del proyecto y escribe:
  ```bash
  py -m pip install PyQt5 requests
  ```

## 2. CÓMO EJECUTAR

Para iniciar a Bigotes, abre una terminal en la carpeta raíz y lanza:
```bash
py main.py
```

Si prefieres ejecutarlo sin que se vea la consola negra de fondo:
```bash
pyw main.py
```

## 3. ¡CLIMA REAL-TIME!

Bigotes ahora cambia su apariencia según el tiempo en tu ciudad:

### 1. Regístrate gratis en https://openweathermap.org/

### 2. Confirma tu email (revisa SPAM) y espera 60 min a que se active.

### 3. En Ajustes (Clic derecho), pega tu "API Key" y tu Ciudad.

### PRIORIDADES VISUALES:

- Lluvia (P1): Se activa con lluvia o tormenta (rain.png).
- Frío (P2): Se activa si la temperatura es < 15°C (cold.png).
- Sol (P3): Estado por defecto / templado (sun.png).
- Calor (P4): Se activa si la temperatura es > 27°C (hot.png).

## 4. ALARMAS INFINITAS Y PERSONALIZABLES

Desde el menú de CONFIGURACIÓN (Clic derecho) puedes:

- AÑADIR (+): Crea todas las filas que necesites.
- PERSONALIZAR: Escribe el mensaje que dirá el gato en cada una.
- BORRAR (X): Elimina alarmas antiguas.
- FORMATO: Usa siempre HH:MM:SS (Ejemplo: 16:20:00).

## 5. CONTROLES DE LA MASCOTA VIRTUAL

- CLIC IZQUIERDO: Cambia su estado (Quieto / Caminar / Jugar).
- CLIC DERECHO: Abre el menú de Ajustes o Cerrar.
- ARRASTRAR: Mueve al gato por la pantalla.
  \*CONSEJO: Si mantienes CTRL pulsado mientras lo mueves,
  no interrumpirás lo que esté haciendo (útil si duerme).

## 6. ARRANCAR CON WINDOWS (MODO SILENCIOSO)

Para que Bigotes arranque solo al encender el PC:

### PASO 1: Crea un archivo 'lanzar_bigotes.bat' en la carpeta con:

```bash
@echo off
cd /d "%~dp0"
start "" pythonw main.py
```

### PASO 2:

#### 1. Clic derecho en el .bat -> Crear acceso directo.

#### 2. Pulsa Win+R, escribe 'shell:startup' y pulsa Enter.

#### 3. Pega el acceso directo dentro de esa carpeta.

## 7. ESTRUCTURA INTERNA (MODULAR)

```
/BigotesApp
  |-- main.py             (El motor de arranque)
  |-- config_bigotes.json (Configuración, Clima y Alarmas)
  |-- /core               (Lógica del clima, física y guardado)
  |-- /ui                 (Ventanas, menús y widget del gato)
  |-- /assets             (Carpetas de animaciones y clima)
      |-- /weather        (sun.png, rain.png, cold.png, hot.png)
      |-- /walk, /play, /sleep (Animaciones PNG)
```

---

<p>
  <img src="assets/bigotes.png" alt="Bigotes" width="250">
</p>

# ¡Disfruta de la compañía de Bigotes!
