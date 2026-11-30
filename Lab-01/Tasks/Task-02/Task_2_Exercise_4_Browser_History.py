from selenium import webdriver
import time

# 1. Launch Chrome
driver = webdriver.Chrome()

# 2. Open three web pages in sequence
driver.get("https://www.google.com")
time.sleep(2)

driver.get("https://www.wikipedia.org")
time.sleep(2)

driver.get("https://www.python.org")
time.sleep(2)

# 3. Use back() twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

# 4. Print current page title after Back operations
print("After Back Twice")
print("Title:", driver.title)

# 5. Use forward() once
driver.forward()
time.sleep(2)

# 6. Print current page title again
print("After Forward Once")
print("Title:", driver.title)

# 7. Close the browser
driver.quit()