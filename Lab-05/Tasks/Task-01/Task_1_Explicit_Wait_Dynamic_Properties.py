from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # 1. Wait for Enable After button to become clickable
    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    enable_button.click()

    print("Enable After button clicked successfully.")

    # 2. Wait for Color Change element to become visible
    color_element = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color Change element is visible.")
    print("Text:", color_element.text)

    # 3. Wait for Visible After button to become visible
    visible_button = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )

    print("Visible After button is visible.")

finally:
    driver.quit()