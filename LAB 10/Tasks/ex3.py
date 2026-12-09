from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
try:
    driver.get("https://demoqa.com/alerts")
    driver.find_element(By.ID, "promtButton").click()
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt Message:", prompt.text)
    # Enter name
    name = "Taha"
    prompt.send_keys(name)
    prompt.accept()
    # Verify response
    result = driver.find_element(By.ID, "promptResult")
    print("Prompt Response:", result.text)
    if name in result.text:
        print("Verification Successful!")
    else:
        print("Verification Failed!")
finally:
    driver.quit()
time.sleep(5)