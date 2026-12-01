import logging
import re
from base64 import b64encode
from datetime import datetime

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.common.exceptions import WebDriverException


logger = logging.getLogger(__name__)


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Ejecuta Chrome sin abrir una ventana.")


@pytest.fixture
def driver(request):
    """Usa una sesión de Chrome nueva para cada prueba de UI."""
    opciones = webdriver.ChromeOptions()
    opciones.add_argument("--window-size=1440,1000")
    if request.config.getoption("--headless"):
        opciones.add_argument("--headless")

    logger.info("Iniciar Chrome para %s", request.node.name)
    with webdriver.Chrome(options=opciones) as navegador:
        navegador.set_page_load_timeout(30)
        yield navegador


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    reporte = yield
    navegador = item.funcargs.get("driver")
    if not reporte.failed or reporte.when == "teardown" or navegador is None:
        return reporte

    try:
        imagen = navegador.get_screenshot_as_png()
    except WebDriverException:
        logger.warning("No se pudo capturar la pantalla de %s", item.name, exc_info=True)
        return reporte

    fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S-%f")
    test = re.sub(r"[^a-zA-Z0-9_-]+", "_", item.name).strip("_")[:120]
    archivo = f"{test}_{fecha}.png"
    ruta = item.config.rootpath / "reports" / "screenshots" / archivo
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_bytes(imagen)
        logger.info("Captura guardada en %s", ruta)
    except OSError:
        logger.warning("No se pudo guardar la captura en %s", ruta, exc_info=True)

    # El contenido en base64 permite abrir el HTML sin el archivo PNG.
    captura = extras.png(b64encode(imagen).decode("ascii"), name=archivo)
    reporte.extras = [*getattr(reporte, "extras", []), captura]
    return reporte
