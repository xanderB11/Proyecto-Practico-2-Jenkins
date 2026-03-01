from base import iniciar_driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

driver, wait = iniciar_driver()

# --- IFRAME ---
wait.until(EC.element_to_be_clickable((By.ID, "iframe"))).click()
driver.switch_to.window(driver.window_handles[1])

# Cambiar al iframe
wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "frame")))
driver.find_element(By.LINK_TEXT, "Our Products").click()

# Volver al contenido principal
driver.switch_to.default_content()
driver.close()

# --- POPUPS ---
driver.switch_to.window(driver.window_handles[0])
wait.until(EC.element_to_be_clickable((By.ID, "popup-alerts"))).click()
driver.switch_to.window(driver.window_handles[1])

# Alert de sistema (como el de tu ejemplo)
driver.find_element(By.ID, "button1").click()
wait.until(EC.alert_is_present())
print("Texto del Alert:", driver.switch_to.alert.text)
driver.switch_to.alert.accept()

# Confirm (botón cancelar)
driver.find_element(By.ID, "button4").click()
wait.until(EC.alert_is_present())
driver.switch_to.alert.dismiss()

print("✅ Iframes y Alertas completados")
driver.quit()