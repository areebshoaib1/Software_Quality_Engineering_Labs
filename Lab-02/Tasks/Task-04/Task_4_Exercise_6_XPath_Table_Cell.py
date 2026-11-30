from selenium import webdriver
from selenium.webdriver.common.by import By

# Launch Chrome browser
driver = webdriver.Chrome()

# Open the Companies Table practice page
driver.get('https://app.thetestingacademy.com/playwright/tables/webtable')

# Locate the 2nd <td> inside the 3rd <tr> of the companies table
# The table's id is "companies-table" (from the page source)
# XPath: //table[@id='companies-table']/tbody/tr[3]/td[2]
cell = driver.find_element(By.XPATH, '//table[@id="companies-table"]/tbody/tr[3]/td[2]')

# Print the located cell's text
print('Text of the cell (3rd row, 2nd column):', cell.text)

# Close the browser
driver.quit()