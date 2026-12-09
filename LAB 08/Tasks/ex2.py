from selenium import webdriver
from selenium.webdriver.common.by import By
import time
# 1. Launch Chrome
driver = webdriver.Chrome()

# 2. Open login page
driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)
# 3. Locate username using ID
username1 = driver.find_element(By.ID, "username")
print("Username field found using ID")

# 4. Locate username using NAME
username2 = driver.find_element(By.NAME, "username")
print("Username field found using NAME")

# 5. Locate username using XPath
username3 = driver.find_element(
    By.XPATH, '//input[@id="username"]'
)
print("Username field found using XPATH")

# 6. Close browser
driver.quit()
