from base import iniciar_driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

driver, wait = iniciar_driver()

# 1. Entrar al portal
wait.until(EC.presence_of_element_located((By.XPATH, '//h1[text()="LOGIN PORTAL"]'))).click()
driver.switch_to.window(driver.window_handles[1])

# -------- CASO POSITIVO --------
wait.until(EC.presence_of_element_located((By.ID, "text"))).send_keys("webdriver")
driver.find_element(By.ID, "password").send_keys("webdriver123")
driver.find_element(By.ID, "login-button").click()

# Validar Alerta
wait.until(EC.alert_is_present())
alerta = driver.switch_to.alert
print("Alerta Positiva:", alerta.text)
alerta.accept()

driver.refresh() # Limpiar para el siguiente caso

# -------- CASO NEGATIVO --------
wait.until(EC.presence_of_element_located((By.ID, "text"))).send_keys("usuario_erroneo")
driver.find_element(By.ID, "password").send_keys("clave123")
driver.find_element(By.ID, "login-button").click()

wait.until(EC.alert_is_present())
print("Alerta Negativa:", driver.switch_to.alert.text)
driver.switch_to.alert.accept()

time.sleep(2)
driver.quit()