from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")
driver.maximize_window()

# Click prompt button
driver.find_element(By.ID, "promtButton").click()

# Switch to prompt
alert = driver.switch_to.alert

print("Prompt Message:", alert.text)

# Enter name
name = "Areeb"
alert.send_keys(name)

# Accept prompt
alert.accept()

# Verify response
result = driver.find_element(By.ID, "promptResult").text

print("Prompt Result:", result)

# Verify entered name
if name in result:
    print("PASS: Name is displayed in the response.")
else:
    print("FAIL: Name is not displayed.")

driver.quit()