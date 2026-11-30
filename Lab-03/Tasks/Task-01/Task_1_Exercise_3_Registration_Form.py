
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")

    # Enter first name, last name, and email
    first_name = driver.find_element(By.ID, "firstName")
    first_name.send_keys("Areeb")

    last_name = driver.find_element(By.ID, "lastName")
    last_name.send_keys("Shoaib")

    email = driver.find_element(By.ID, "userEmail")
    email.send_keys("areeb@example.com")

    # Select the Male gender option using its label
    gender = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
    driver.execute_script("arguments[0].click();", gender)

    # Enter a 10-digit mobile number
    mobile = driver.find_element(By.ID, "userNumber")
    mobile.send_keys("0300123456")

    # Verify entered values
    print("First Name:", first_name.get_attribute("value"))
    print("Last Name:", last_name.get_attribute("value"))
    print("Email:", email.get_attribute("value"))
    print("Gender Selected:", driver.find_element(
        By.ID, "gender-radio-1"
    ).is_selected())
    print("Mobile:", mobile.get_attribute("value"))

finally:
    driver.quit()
