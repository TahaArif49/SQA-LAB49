from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Launch Chrome
driver = webdriver.Chrome()

# 2. Open Wikipedia homepage
driver.get("https://www.wikipedia.org")

# 3. Locate all anchor (a) elements
links = driver.find_elements(By.TAG_NAME, "a")

# 4. Print total number of links
print("Total links on Wikipedia:", len(links))

# 5. Close browser
driver.quit()
