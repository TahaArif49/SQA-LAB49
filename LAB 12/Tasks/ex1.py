
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    websites = {
        "Google": "https://www.google.com",
        "Wikipedia": "https://www.wikipedia.org",
        "Python": "https://www.python.org"
    }

    driver.maximize_window()

    for name, url in websites.items():
        driver.get(url)
        time.sleep(2)

        filename = name.lower() + "_screenshot.png"

        driver.save_screenshot(filename)

        print(filename, "saved successfully.")

finally:
    driver.quit()
