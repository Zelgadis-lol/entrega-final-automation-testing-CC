import json
import logging
from pathlib import Path

import pytest

from pages.carrito import PaginaCarrito
from pages.checkout import (
    PaginaConfirmacionCheckout,
    PaginaDatosCheckout,
    PaginaResumenCheckout,
)
from pages.inventario import PaginaInventario
from pages.login import PaginaLogin


logger = logging.getLogger(__name__)
pytestmark = pytest.mark.ui
ruta_datos = Path(__file__).resolve().parents[1] / "data" / "saucedemo.json"
datos = json.loads(ruta_datos.read_text(encoding="utf-8"))


@pytest.fixture
def inventario(driver):
    login = PaginaLogin(driver)
    login.abrir()
    login.iniciar_sesion(**datos["login_valido"])

    pagina = PaginaInventario(driver)
    pagina.esperar_carga()
    return pagina


def test_login_exitoso(inventario):
    assert inventario.obtener_encabezado() == ("Products", "Swag Labs")


@pytest.mark.parametrize("caso", datos["login_invalido"].values(), ids=datos["login_invalido"])
def test_login_invalido(driver, caso):
    login = PaginaLogin(driver)
    login.abrir()
    login.iniciar_sesion(caso["usuario"], caso["password"])

    assert login.obtener_error() == caso["mensaje"]
    assert login.formulario_visible()


def test_catalogo_de_productos(inventario):
    titulo, _ = inventario.obtener_encabezado()
    nombre, precio = inventario.datos_primer_producto()
    logger.info("Primer producto del catálogo: %s, %s", nombre, precio)

    assert titulo == "Products"
    assert inventario.menu_visible()
    assert inventario.filtro_visible()
    assert nombre
    assert precio


def test_agregar_producto_al_carrito(driver, inventario):
    producto = inventario.datos_primer_producto()
    inventario.agregar_primer_producto()
    assert inventario.cantidad_en_carrito() == "1"
    inventario.abrir_carrito()

    carrito = PaginaCarrito(driver)
    carrito.esperar_carga()
    assert carrito.datos_producto() == producto


@pytest.mark.parametrize("comprador", datos["compradores"].values(), ids=datos["compradores"])
def test_checkout_completo(driver, inventario, comprador):
    producto = inventario.datos_primer_producto()
    inventario.agregar_primer_producto()
    inventario.abrir_carrito()

    carrito = PaginaCarrito(driver)
    carrito.esperar_carga()
    assert carrito.datos_producto() == producto
    carrito.iniciar_checkout()

    datos_checkout = PaginaDatosCheckout(driver)
    datos_checkout.esperar_carga()
    datos_checkout.continuar_con_datos(**comprador)

    resumen = PaginaResumenCheckout(driver)
    resumen.esperar_carga()
    assert resumen.datos_producto() == producto
    resumen.confirmar_pedido()

    confirmacion = PaginaConfirmacionCheckout(driver)
    confirmacion.esperar_carga()
    assert confirmacion.obtener_confirmacion() == "Thank you for your order!"
