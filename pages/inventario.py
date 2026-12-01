import logging

from selenium.webdriver.common.by import By

from pages.base import Pagina


logger = logging.getLogger(__name__)


class PaginaInventario(Pagina):
    ruta = "/inventory.html"
    titulo = (By.CLASS_NAME, "title")
    marca = (By.CLASS_NAME, "app_logo")
    menu = (By.ID, "react-burger-menu-btn")
    filtro = (By.CLASS_NAME, "product_sort_container")
    productos = (By.CLASS_NAME, "inventory_item")
    nombre = (By.CLASS_NAME, "inventory_item_name")
    precio = (By.CLASS_NAME, "inventory_item_price")
    agregar = (By.CSS_SELECTOR, '[data-test^="add-to-cart-"]')
    enlace_carrito = (By.CLASS_NAME, "shopping_cart_link")
    contador_carrito = (By.CLASS_NAME, "shopping_cart_badge")

    def obtener_encabezado(self):
        return self.visible(self.titulo).text, self.visible(self.marca).text

    def menu_visible(self):
        return self.visible(self.menu).is_displayed()

    def filtro_visible(self):
        return self.visible(self.filtro).is_displayed()

    def datos_primer_producto(self):
        producto = self.visible(self.productos)
        return producto.find_element(*self.nombre).text, producto.find_element(*self.precio).text

    def agregar_primer_producto(self):
        producto = self.visible(self.productos)
        logger.info("Agregar al carrito %s", producto.find_element(*self.nombre).text)
        producto.find_element(*self.agregar).click()

    def cantidad_en_carrito(self):
        return self.visible(self.contador_carrito).text

    def abrir_carrito(self):
        logger.info("Abrir el carrito")
        self.pulsar(self.enlace_carrito)
