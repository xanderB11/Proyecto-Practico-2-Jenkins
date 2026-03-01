from base import iniciar_driver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

driver, wait = iniciar_driver()

wait.until(EC.presence_of_element_located((By.XPATH, '//h1[text()="TO DO LIST"]'))).click()
driver.switch_to.window(driver.window_handles[1])

# Agregar tarea
input_task = wait.until(EC.presence_of_element_located((By.TAG_NAME, "input")))
input_task.send_keys("Estudiar Selenium para el Taller")
input_task.send_keys(Keys.ENTER)

# Marcar como completada
tarea = wait.until(EC.presence_of_element_located((By.XPATH, "//li[contains(text(), 'Estudiar Selenium')]")))
tarea.click()

# Eliminar (Hover y click en el basurero)
basurero = tarea.find_element(By.TAG_NAME, "span")
ActionChains(driver).move_to_element(tarea).click(basurero).perform()

print("✅ To Do List: Tarea completada y eliminada correctamente")
time.sleep(2)
driver.quit()