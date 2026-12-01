# Proyecto final de Automation Testing

Framework de pruebas automatizadas para verificar los flujos de compra de SauceDemo y las respuestas de la API pública JSONPlaceholder. Cada caso de UI usa una sesión nueva de Chrome y cada caso de API usa una sesión nueva de Requests.

## Tecnologías

- Python y Pytest para ejecutar y parametrizar las pruebas.
- Selenium WebDriver y Chrome para la interfaz web.
- Requests para las peticiones HTTP.
- pytest-html para el reporte y `logging` de Python para el registro de pasos.

## Estructura

```text
data/saucedemo.json            Datos públicos de prueba y compradores ficticios
pages/                        Page Objects de login, inventario, carrito y checkout
tests/conftest.py              Fixture de Chrome y captura de pantalla ante fallas
tests/test_saucedemo.py         Pruebas de UI
tests/test_jsonplaceholder.py  Pruebas de API
utils/helpers.py               Esperas explícitas de Selenium
pytest.ini                    Marcadores, reporte HTML y log
requirements.txt              Dependencias
reports/                      Archivos generados al ejecutar las pruebas
```

## Instalación

Se necesita Python 3.11 o superior, Google Chrome y acceso a internet para las pruebas de integración. Selenium Manager busca un ChromeDriver compatible con Chrome. En la primera ejecución puede necesitar descargarlo.

Desde la raíz del proyecto, en Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

En macOS o Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Ejecución

En Windows PowerShell, desde la raíz del proyecto:

```powershell
# Suite completa sin abrir una ventana de Chrome
.\.venv\Scripts\python.exe -m pytest -v --headless

# Solo interfaz, con Chrome visible
.\.venv\Scripts\python.exe -m pytest -v -m ui

# Solo API
.\.venv\Scripts\python.exe -m pytest -v -m api
```

En macOS o Linux usá `.venv/bin/python` en lugar de `.\.venv\Scripts\python.exe`.

Si ya tenés un ChromeDriver compatible y Selenium Manager no puede descargarlo, indicá la ruta en la variable de entorno `SE_CHROMEDRIVER`. Por ejemplo, en PowerShell se puede usar `$env:SE_CHROMEDRIVER = 'C:\ruta\chromedriver.exe'`.

## Cobertura

**SauceDemo** tiene cinco casos y siete ejecuciones. Se comprueba el login válido, el rechazo de una contraseña incorrecta y de un usuario bloqueado, la presentación del catálogo, la incorporación de un producto y su precio al carrito, y el checkout hasta la confirmación. Las variantes de login negativo y checkout se cargan desde `data/saucedemo.json`.

**JSONPlaceholder** tiene cinco casos. Se comprueba un GET exitoso, la creación simulada por POST, el borrado simulado por DELETE, el HTTP 404 de una publicación inexistente y un flujo que usa el ID de una publicación para consultar sus comentarios. Las escrituras son simuladas por el servicio. [Guía de JSONPlaceholder](https://jsonplaceholder.typicode.com/guide/)

## Reportes

Abrí `reports/reporte.html` en el navegador al terminar la ejecución. El resumen cuenta los casos por estado y la tabla muestra el nombre, el resultado y la duración de cada ejecución. Expandí la fila de un fallo para consultar el detalle de la aserción, los mensajes registrados y, si Chrome estaba disponible, la captura adjunta.

Las capturas también se guardan en `reports/screenshots/` con el nombre del caso y la fecha y hora. Si Chrome falla antes de abrir una sesión, el reporte muestra el error de preparación. El registro completo queda en `reports/ejecucion.log` e incluye los pasos de UI, los métodos y las rutas de API y los códigos HTTP recibidos. El HTML y el log se sobrescriben en cada ejecución.
