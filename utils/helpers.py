from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_LOGIN = "https://www.saucedemo.com/"
USUARIO_VALIDO = "standard_user"
PASSWORD_VALIDO = "secret_sauce"


def esperar_elemento(driver, locator, tiempo=5):
    """Espera hasta que un elemento sea visible en la pagina."""
    wait = WebDriverWait(driver, tiempo)
    return wait.until(EC.visibility_of_element_located(locator))


def esperar_url(driver, texto_url, tiempo=5):
    """Espera hasta que la URL contenga un texto."""
    wait = WebDriverWait(driver, tiempo)
    wait.until(EC.url_contains(texto_url))


def hacer_login(driver):
    """Abre SauceDemo e inicia sesion con credenciales validas."""
    driver.get(URL_LOGIN)

    usuario = esperar_elemento(driver, (By.ID, "user-name"))
    password = esperar_elemento(driver, (By.ID, "password"))
    boton_login = esperar_elemento(driver, (By.ID, "login-button"))

    usuario.send_keys(USUARIO_VALIDO)
    password.send_keys(PASSWORD_VALIDO)
    boton_login.click()

    esperar_url(driver, "/inventory.html")


def obtener_primer_producto(driver):
    """Devuelve el nombre y precio del primer producto visible."""
    nombre = esperar_elemento(driver, (By.CLASS_NAME, "inventory_item_name")).text
    precio = esperar_elemento(driver, (By.CLASS_NAME, "inventory_item_price")).text

    return nombre, precio
