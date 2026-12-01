from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.helpers import esperar_elemento, esperar_url


class Pagina:
    ruta = "/"

    def __init__(self, driver):
        self.driver = driver

    def esperar_carga(self):
        esperar_url(self.driver, self.ruta)

    def visible(self, localizador):
        return esperar_elemento(self.driver, localizador)

    def pulsar(self, localizador):
        espera = WebDriverWait(self.driver, 5)
        espera.until(EC.element_to_be_clickable(localizador)).click()
