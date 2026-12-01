import logging

from selenium.webdriver.common.by import By

from pages.base import Pagina


logger = logging.getLogger(__name__)


class PaginaLogin(Pagina):
    url = "https://www.saucedemo.com/"
    campo_usuario = (By.ID, "user-name")
    campo_password = (By.ID, "password")
    boton_login = (By.ID, "login-button")
    mensaje_error = (By.CSS_SELECTOR, '[data-test="error"]')

    def abrir(self):
        logger.info("Abrir SauceDemo")
        self.driver.get(self.url)

    def iniciar_sesion(self, usuario, password):
        logger.info("Enviar formulario de inicio de sesión")
        self.visible(self.campo_usuario).send_keys(usuario)
        self.visible(self.campo_password).send_keys(password)
        self.pulsar(self.boton_login)

    def obtener_error(self):
        return self.visible(self.mensaje_error).text

    def formulario_visible(self):
        return self.visible(self.boton_login).is_displayed()
