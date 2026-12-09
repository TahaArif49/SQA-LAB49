from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Launch Chrome
driver = webdriver.Chrome()
# 2. Open DemoQA practice form
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)
# 3. Locate radio buttons
male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")
# 4. Select Male option
driver.find_element(
    By.XPATH, '//label[@for="gender-radio-1"]'
).click()
# 5. Verify Male selection
print("Male Selected:", male.is_selected())
# 6. Select Female option
driver.find_element(
    By.XPATH, '//label[@for="gender-radio-2"]'
).click()
# 7. Verify both radio button states
print("Male Selected:", male.is_selected())
print("Female Selected:", female.is_selected())
# 8. Close browser
driver.quit()
