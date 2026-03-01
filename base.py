import os
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait

def iniciar_driver():
    # Buscamos el driver en la carpeta superior 'drivers'
    ruta_base = os.path.dirname(os.path.abspath(__file__))
    ruta_driver = os.path.join(ruta_base, "..", "drivers", "msedgedriver.exe")
    
    service = Service(executable_path=ruta_driver)
    driver = webdriver.Edge(service=service)
    driver.maximize_window()
    
    # Definimos el wait como en tu ejemplo
    wait = WebDriverWait(driver, 10)
    driver.get("https://webdriveruniversity.com/")
    
    return driver, wait