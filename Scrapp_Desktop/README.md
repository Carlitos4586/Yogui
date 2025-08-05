# TIGO---Registradur-a---iniciativa-4

# AnyDesk Automation with Python

Este proyecto es una prueba de concepto para automatizar la conexión remota usando **AnyDesk** en sistemas Windows. Utiliza `pyautogui` para simular interacciones de usuario sobre la interfaz gráfica de AnyDesk.

## 📁 Estructura del Proyecto

```
anydesk_automation/
│
├── main.py                          # Script principal que ejecuta la automatización
├── automation/
│   └── anydesk_controller.py       # Lógica principal de automatización (Singleton)
├── tests/
│   └── test_anydesk_controller.py  # Pruebas unitarias básicas del patrón Singleton
├── requirements.txt                # Dependencias del proyecto
```

## ⚙️ Requisitos

- Python 3.7+
- Sistema operativo Windows
- Anydesk instalado en `C:\Program Files (x86)\AnyDesk\AnyDesk.exe`
- Monitor con resolución que permita usar las posiciones por defecto (ajustable)

### Instalación de dependencias

```bash
pip install -r requirements.txt
```

## 🚀 Cómo usar

1. Abre una consola y ubícate en la raíz del proyecto.
2. Ejecuta el archivo principal:

```bash
python main.py
```

3. El script abrirá AnyDesk (si no está ya abierto), ingresará un ID remoto y conectará. Si se proporciona contraseña, también la insertará automáticamente.

### Modificar el ID y contraseña

En `main.py`, reemplaza con los datos reales:

```python
controller.connect_to_remote("123456789", password="mi_contraseña_segura")
```

## 🔒 Soporte para Contraseña

Si el equipo remoto requiere contraseña, puedes pasarla como segundo argumento en `connect_to_remote()`.

## ⚠️ Detección de errores

Está preparado para implementar detección visual de errores con capturas de pantalla. Por ejemplo:

```python
if pyautogui.locateOnScreen("access_denied.png"):
    print("Acceso denegado detectado.")
```

Puedes capturar imágenes de errores típicos con herramientas de captura de pantalla y almacenarlas en la carpeta del proyecto.

## 🧪 Pruebas Unitarias

Para ejecutar las pruebas:

```bash
python -m unittest discover tests
```

Actualmente solo verifica que se mantiene el patrón Singleton.

## 🔐 Seguridad

Este proyecto automatiza la interfaz de usuario.

