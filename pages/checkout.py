import logging

from selenium.webdriver.common.by import By

from pages.base import Pagina


logger = logging.getLogger(__name__)


class PaginaDatosCheckout(Pagina):
    ruta = "/checkout-step-one.html"
    campo_nombre = (By.ID, "first-name")
    campo_apellido = (By.ID, "last-name")
    campo_codigo_postal = (By.ID, "postal-code")
    boton_continuar = (By.ID, "continue")

    def continuar_con_datos(self, nombre, apellido, codigo_postal):
        logger.info("Completar el formulario de checkout")
        self.visible(self.campo_nombre).send_keys(nombre)
        self.visible(self.campo_apellido).send_keys(apellido)
        self.visible(self.campo_codigo_postal).send_keys(codigo_postal)
        self.pulsar(self.boton_continuar)


class PaginaResumenCheckout(Pagina):
    ruta = "/checkout-step-two.html"
    producto = (By.CLASS_NAME, "inventory_item_name")
    precio = (By.CLASS_NAME, "inventory_item_price")
    boton_finalizar = (By.ID, "finish")

    def datos_producto(self):
        return self.visible(self.producto).text, self.visible(self.precio).text

    def confirmar_pedido(self):
        logger.info("Confirmar el pedido")
        self.pulsar(self.boton_finalizar)


class PaginaConfirmacionCheckout(Pagina):
    ruta = "/checkout-complete.html"
    encabezado = (By.CLASS_NAME, "complete-header")

    def obtener_confirmacion(self):
        return self.visible(self.encabezado).text
