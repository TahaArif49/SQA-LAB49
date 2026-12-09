from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)
    # Wait for Enable After button to become clickable
    enable_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    enable_btn.click()
    print("Enable After button clicked successfully.")
    # Wait for Color Change element to become visible
    color_btn = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color Change button is visible:", color_btn.text)
    # Wait for Visible After button to appear
    visible_btn = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    print("Visible After button appeared:", visible_btn.text)
    # Click the visible button
    visible_btn.click()
    print("Visible After button clicked successfully.")
finally:
    driver.quit()
time.sleep(5)