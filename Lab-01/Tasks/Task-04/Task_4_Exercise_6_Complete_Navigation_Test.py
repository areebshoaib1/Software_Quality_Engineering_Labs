from selenium import webdriver
import time

# 1. Launch Chrome and maximize the browser
driver = webdriver.Chrome()
driver.maximize_window()

# 2. Open the first website
driver.get("https://www.google.com")
print("First Website")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

# 3. Navigate to the second website
driver.get("https://www.wikipedia.org")
print("\nSecond Website")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

# 4. Use back()
driver.back()
time.sleep(2)
print("\nAfter Back")
print("Title:", driver.title)

# 5. Use forward()
driver.forward()
time.sleep(2)
print("\nAfter Forward")
print("Title:", driver.title)

# 6. Refresh the page
driver.refresh()
time.sleep(2)
print("\nAfter Refresh")
print("Title:", driver.title)

# 7. Close the browser
driver.quit()