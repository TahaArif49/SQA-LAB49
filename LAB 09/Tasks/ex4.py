from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# 1. Launch Chrome
driver = webdriver.Chrome()
# 2. Open dropdown page
driver.get("https://the-internet.herokuapp.com/dropdown")
# 3. Locate dropdown
dropdown = driver.find_element(By.ID, "dropdown")
# 4. Create Select object
select = Select(dropdown)
# 5. Select by visible text
select.select_by_visible_text("Option 1")
print("Selected by Text:", select.first_selected_option.text)
# 6. Select by index
select.select_by_index(2)
print("Selected by Index:", select.first_selected_option.text)
# 7. Select by value
select.select_by_value("1")
print("Selected by Value:", select.first_selected_option.text)
# 8. Close browser
driver.quit()
