from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://en.wikipedia.org/wiki/Main_Page')

links = driver.find_elements(By.TAG_NAME, 'a')
print('Total links on Wikipedia homepage:', len(links))

driver.quit()