import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By  #es para importar el selector By
import time

def test_cart():
    #primero abrir el navegador
    driver = webdriver.Chrome()

    #manejar los errores: apartir de cuando ingresamos a la web
    try:
        driver.get("http://saucedemo.com/")  # URL de la página de login
        

        #login
        # Localizar los elementos del formulario de login
        usuario = driver.find_element(By.ID, "user-name")
        password = driver.find_element(By.ID, "password")
        boton_login = driver.find_element(By.ID, "login-button")

        # Ingresar las credenciales de login
        usuario.send_keys("standard_user")
        password.send_keys("secret_sauce")
        

        # Hacer clic en el botón de login
        boton_login.click()
        
        # hasta aca es login

        #añadir un producto al carrito
        boton_add = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
        boton_add.click()
        

        #verificar que el contador del carrito se actualice correctamente
        carrito_counter = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        
        amount = carrito_counter.text
        assert amount == "1"  # Verificar que el contador del carrito sea igual a

        #navegar al carrito
        carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
        carrito.click()
          

        #verificar que el producto agregado esté presente en la página del carrito
        producto_carrito = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        texto_producto = producto_carrito[0].text
        assert texto_producto == "Sauce Labs Backpack"  # Verificar que el producto agregado

    finally:
        # Cerrar el navegador al finalizar la prueba
        driver.quit()