from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")
driver.maximize_window()

# Click confirmation button
driver.find_element(By.ID, "confirmButton").click()

# Switch to alert
alert = driver.switch_to.alert
print("Alert Message:", alert.text)

# Dismiss = Cancel
alert.dismiss()

# Get result from page
result = driver.find_element(By.ID, "confirmResult").text

print("Confirmation Result:", result)

driver.quit()