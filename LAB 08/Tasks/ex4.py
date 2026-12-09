from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Launch Chrome
driver = webdriver.Chrome()

# 2. Open a webpage containing an HTML table
driver.get("https://www.w3schools.com/html/html_tables.asp")

# 3. Locate the 2nd td inside the 3rd tr
cell = driver.find_element(
    By.XPATH, '(//table)[1]//tr[3]/td[2]'
)

# 4. Print the located cell's text
print("Located Table Cell:", cell.text)

# 5. Close browser
driver.quit()
