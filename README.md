# Pre-entrega Automation Testing

Proyecto basico de automatizacion web usando Python, Pytest y Selenium WebDriver.

El sitio utilizado para las pruebas es:

https://www.saucedemo.com/

## Proposito del proyecto

Automatizar pruebas simples sobre SauceDemo:

- Login con usuario valido.
- Verificacion del catalogo de productos.
- Agregar un producto al carrito.

## Tecnologias utilizadas

- Python
- Pytest
- Selenium WebDriver
- Pytest HTML
- Google Chrome

## Estructura del proyecto

```text
tests/
  test_saucedemo.py

utils/
  helpers.py

reports/

requirements.txt
README.md
```

## Instalacion de dependencias

Desde la carpeta del proyecto, ejecutar:

```bash
pip install -r requirements.txt
```

## Ejecutar las pruebas

Para ejecutar los tests:

```bash
pytest -v
```

Para ejecutar los tests y generar un reporte HTML:

```bash
pytest tests/test_saucedemo.py -v --html=reports/reporte.html
```

## Capturas en caso de error

Si un test falla, se guarda una captura de pantalla automaticamente en:

```text
reports/screenshots/
```

## Usuario usado para las pruebas

```text
Usuario: standard_user
Password: secret_sauce
```

## Descripcion de los tests

### test_login_exitoso

Abre SauceDemo, inicia sesion y valida que se llegue a la pagina de inventario.

### test_catalogo_de_productos

Valida que el catalogo tenga titulo, menu, filtro y productos visibles.
Tambien muestra por consola el nombre y precio del primer producto.

### test_agregar_producto_al_carrito

Agrega el primer producto al carrito, valida que el contador sea 1 y verifica que el producto aparezca en el carrito.
