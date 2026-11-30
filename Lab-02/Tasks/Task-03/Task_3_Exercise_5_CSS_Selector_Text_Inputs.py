from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://www.w3schools.com/html/html_forms.asp')

text_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
print('Number of text input elements:', len(text_inputs))

for i, input_elem in enumerate(text_inputs, 1):
    # Print an identifying attribute, e.g., name or placeholder
    name = input_elem.get_attribute('name')
    placeholder = input_elem.get_attribute('placeholder')
    print(f'Input {i}: name={name}, placeholder={placeholder}')

driver.quit()