from selenium import webdriver
from selenium.webdriver.common.by import By
import time
# 1. Launch Chrome
driver = webdriver.Chrome()
# 2. Open checkbox page
driver.get("https://the-internet.herokuapp.com/checkboxes")
# 3. Locate first checkbox
checkbox = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")[0]
# 4. Check initial state
initial_state = checkbox.is_selected()
print("Initial State:", initial_state)
# 5. Click checkbox
checkbox.click()
# 6. Verify new state
new_state = checkbox.is_selected()
print("After First Click:", new_state)
# 7. Click checkbox again
checkbox.click()
# 8. Verify original state
final_state = checkbox.is_selected()
print("After Second Click:", final_state)
# 9. Close browser
driver.quit()
