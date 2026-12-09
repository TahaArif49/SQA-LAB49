from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
try:
    driver.get("https://demoqa.com/alerts")
    # Simple Alert
    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Simple Alert:", alert.text)
    alert.accept()
    # Confirm Dialog
    driver.find_element(By.ID, "confirmButton").click()
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm Alert:", confirm.text)
    confirm.accept()
    # Prompt Dialog
    driver.find_element(By.ID, "promtButton").click()
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt Alert:", prompt.text)
    prompt.send_keys("Taha Arif")
    prompt.accept()
    time.sleep(5)  
finally:
    driver.quit()
