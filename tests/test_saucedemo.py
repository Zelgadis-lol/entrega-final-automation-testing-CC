from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

from utils.helpers import hacer_login, obtener_primer_producto, esperar_elemento, esperar_url


@pytest.fixture
def driver(request):
    """Abre el navegador antes de cada test y lo cierra al final."""
    navegador = webdriver.Chrome()
    navegador.maximize_window()

    yield navegador

    if request.node.rep_call.failed:
        carpeta = Path("reports/screenshots")
        carpeta.mkdir(parents=True, exist_ok=True)

        fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        nombre_archivo = f"{request.node.name}_{fecha}.png"
        ruta = carpeta / nombre_archivo

        navegador.save_screenshot(str(ruta))

    navegador.quit()


def test_login_exitoso(driver):
    hacer_login(driver)

    titulo = esperar_elemento(driver, (By.CLASS_NAME, "title")).text
    logo = esperar_elemento(driver, (By.CLASS_NAME, "app_logo")).text

    assert "/inventory.html" in driver.current_url
    assert titulo == "Products"
    assert logo == "Swag Labs"


def test_catalogo_de_productos(driver):
    hacer_login(driver)

    titulo = esperar_elemento(driver, (By.CLASS_NAME, "title")).text
    menu = esperar_elemento(driver, (By.ID, "react-burger-menu-btn"))
    filtro = esperar_elemento(driver, (By.CLASS_NAME, "product_sort_container"))
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")

    nombre, precio = obtener_primer_producto(driver)

    print(f"Primer producto: {nombre}")
    print(f"Precio: {precio}")

    assert titulo == "Products"
    assert menu.is_displayed()
    assert filtro.is_displayed()
    assert len(productos) > 0
    assert nombre != ""
    assert precio != ""


def test_agregar_producto_al_carrito(driver):
    hacer_login(driver)

    nombre_producto, precio_producto = obtener_primer_producto(driver)

    boton_agregar = esperar_elemento(driver, (By.ID, "add-to-cart-sauce-labs-backpack"))
    boton_agregar.click()

    contador_carrito = esperar_elemento(driver, (By.CLASS_NAME, "shopping_cart_badge")).text
    carrito = esperar_elemento(driver, (By.CLASS_NAME, "shopping_cart_link"))
    carrito.click()
    esperar_url(driver, "/cart.html")

    producto_en_carrito = esperar_elemento(driver, (By.CSS_SELECTOR, ".cart_item .inventory_item_name")).text
    precio_en_carrito = esperar_elemento(driver, (By.CSS_SELECTOR, ".cart_item .inventory_item_price")).text

    assert contador_carrito == "1"
    assert producto_en_carrito == nombre_producto
    assert precio_en_carrito == precio_producto
