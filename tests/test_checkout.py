from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.logger import logger

def test_checkout(driver):
    try:
        logger.info("Prueba checkout")
        login_page = LoginPage(driver)
        cart_page =CartPage(driver)
        checkout_page = CheckoutPage(driver)

        driver.get("https://www.saucedemo.com/")
        logger.info("Pagina abierta correctamente")

        login_page.login("standard_user","secret_sauce")
        logger.info("Sesion iniciada correctamente")

        #Anadir un producto
        cart_page.agregar_producto(driver)
        logger.info("Agregando primer producto al carrito de compras")

        #Navegar al carrito de compras
        logger.info("Navegacion al carrito para realizar el checkout")
        cart_page.ingresar_a_carrito()
        
        #Ir a checkout page
        logger.info("Navegacion a la pagina de checkout")
        checkout_page.navegar_a_checkout()

        #Completar los campos requeridos
        logger.info("Ingreso de datos requeridos para el checkout")
        checkout_page.ingresar_nombre("Maria")
        checkout_page.ingresar_apellido("Test")
        checkout_page.ingresar_zip_code("1234")

        #Navegar a Checkout: Overview 
        checkout_page.hacer_click_continue() 

        #Validar producto en checkout
        logger.info("Validacion del producto en pagina checkout")
        assert cart_page.nombre_producto_1() == "Sauce Labs Backpack"
        logger.info("Nombre del producto agregado correcto")
        assert cart_page.precio_producto_1() == "$29.99"
        logger.info("Precio del producto agregado correcto")

        #Click Finish
        logger.info("Click en el boton para finalizar compra")
        checkout_page.hacer_click_finish()

        #Verificar mensaje de compra exitosa
        assert checkout_page.mensaje_checkout() == 'Thank you for your order!'
        logger.info("Mesaje de compra exitosa correcto")

    except Exception:
        logger.exception("Error durante la prueba de checkout")
        raise        