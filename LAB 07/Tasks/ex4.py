from selenium import webdriver
import time
# 1. Launch Chrome and maximize browser window
driver = webdriver.Chrome()
driver.maximize_window()
# 2. Open first website
driver.get("https://www.google.com")
time.sleep(2)
print("First Website:")
print("Title:", driver.title)
print("URL:", driver.current_url)
# 3. Navigate to second website
driver.get("https://www.wikipedia.org")
time.sleep(2)
print("\nSecond Website:")
print("Title:", driver.title)
print("URL:", driver.current_url)
# 4. Use back() and print current title
driver.back()
time.sleep(2)
print("\nAfter Back:")
print("Current Title:", driver.title)
# 5. Use forward() and print current title
driver.forward()
time.sleep(2)
print("\nAfter Forward:")
print("Current Title:", driver.title)
# 6. Refresh the page and print title again
driver.refresh()
time.sleep(2)
print("\nAfter Refresh:")
print("Current Title:", driver.title)
# 7. Close browser
driver.quit()
