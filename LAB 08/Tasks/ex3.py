from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Launch Chrome
driver = webdriver.Chrome()

# 2. Open a page containing a form
driver.get("https://www.w3schools.com/html/html_forms.asp")

# 3. Find all text input elements using CSS Selector
text_inputs = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="text"]'
)

# 4. Print total number of matching elements
print("Total text input fields:", len(text_inputs))

# 5. Print identifying attribute of each element
for field in text_inputs:
    identifier = (
        field.get_attribute("id")
        or field.get_attribute("name")
        or field.get_attribute("placeholder")
    )
    print("Input Field:", identifier)

# 6. Close browser
driver.quit()
