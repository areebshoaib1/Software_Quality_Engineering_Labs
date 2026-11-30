from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")
driver.maximize_window()

# -------- ACCEPT --------
driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)

alert.accept()

result = driver.find_element(By.ID, "confirmResult").text
print("After Accept:", result)


# -------- DISMISS --------
driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)

alert.dismiss()

result = driver.find_element(By.ID, "confirmResult").text
print("After Dismiss:", result)

driver.quit()