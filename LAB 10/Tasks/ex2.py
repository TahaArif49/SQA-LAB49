from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "confirmButton").click()

    wait.until(EC.alert_is_present())

    confirm = driver.switch_to.alert

    print("Confirm Alert:", confirm.text)

    # Dismiss confirmation dialog (Cancel)
    confirm.dismiss()

    # Capture result
    result = driver.find_element(By.ID, "confirmResult")

    print("Page Result:", result.text)

finally:
    driver.quit()
    time.sleep(5)
