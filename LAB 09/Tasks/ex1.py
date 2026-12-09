from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Launch Chrome
driver = webdriver.Chrome()
driver.maximize_window()
# 2. Open DemoQA practice form
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)
# 3. Enter First Name
first_name = driver.find_element(By.ID, "firstName")
first_name.send_keys("Taha")
# 4. Enter Last Name
last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Arif")
# 5. Enter Email
email = driver.find_element(By.ID, "userEmail")
email.send_keys("Taha49@example.com")
# 6. Select Gender
male = driver.find_element(By.XPATH, '//label[@for="gender-radio-1"]')
male.click()
# 7. Enter Mobile Number
mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("03011111111")
# 8. Verify entered values
print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Gender Selected:", driver.find_element(
    By.ID, "gender-radio-1"
).is_selected())
print("Mobile Number:", mobile.get_attribute("value"))
# 9. Close browser
driver.quit()
