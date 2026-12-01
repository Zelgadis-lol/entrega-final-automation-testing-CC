import logging

from selenium.webdriver.common.by import By

from pages.base import Pagina


logger = logging.getLogger(__name__)


class PaginaCarrito(Pagina):
    ruta = "/cart.html"
    producto = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    precio = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    boton_checkout = (By.ID, "checkout")

    def datos_producto(self):
        return self.visible(self.producto).text, self.visible(self.precio).text

    def iniciar_checkout(self):
        logger.info("Iniciar el checkout")
        self.pulsar(self.boton_checkout)
