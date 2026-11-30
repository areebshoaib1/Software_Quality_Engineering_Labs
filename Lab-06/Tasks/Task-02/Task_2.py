from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://github.com")
    driver.maximize_window()

    # Wait for the header to appear
    header = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "header"))
    )

    # Save only the header screenshot
    header.screenshot("github_header.png")

    print("Header screenshot saved: github_header.png")

finally:
    driver.quit()