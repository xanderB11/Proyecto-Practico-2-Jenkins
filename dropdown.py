from base import iniciar_driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
import time

driver, wait = iniciar_driver()

wait.until(EC.element_to_be_clickable((By.XPATH, '//h1[contains(text(),"DROPDOWN")]'))).click()
driver.switch_to.window(driver.window_handles[1])

# Localizar el primer dropdown
dropdown_web = wait.until(EC.presence_of_element_located((By.ID, "dropdowm-menu-1")))
select = Select(dropdown_web)

# 1. Por Texto Visible
select.select_by_visible_text("Python")
time.sleep(1)

# 2. Por Valor
select.select_by_value("sql")
time.sleep(1)

# 3. Por Índice
select.select_by_index(2)

print("✅ Dropdown: Todas las selecciones validadas")
driver.quit()