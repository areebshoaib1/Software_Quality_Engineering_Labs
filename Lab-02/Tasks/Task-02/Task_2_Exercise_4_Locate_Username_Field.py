from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get('https://www.saucedemo.com/')

# Wait until the username field is present (max 10 seconds)
wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_element_located((By.ID, 'user-name')))

# Strategy 1: By ID
username_by_id = driver.find_element(By.ID, 'user-name')
print('Found username field by ID')

# Strategy 2: By NAME
username_by_name = driver.find_element(By.NAME, 'user-name')
print('Found username field by NAME')

# Strategy 3: By CSS Selector
username_by_css = driver.find_element(By.CSS_SELECTOR, 'input#user-name')
print('Found username field by CSS Selector')

# Strategy 4: By XPath
username_by_xpath = driver.find_element(By.XPATH, '//input[@id="user-name"]')
print('Found username field by XPath')

driver.quit()