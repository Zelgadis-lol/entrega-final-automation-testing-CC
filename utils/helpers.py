from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def esperar_elemento(driver, locator, tiempo=5):
    """Espera hasta que un elemento sea visible en la página."""
    wait = WebDriverWait(driver, tiempo)
    return wait.until(EC.visibility_of_element_located(locator))


def esperar_url(driver, texto_url, tiempo=5):
    """Espera hasta que la URL contenga un texto."""
    wait = WebDriverWait(driver, tiempo)
    wait.until(EC.url_contains(texto_url))
