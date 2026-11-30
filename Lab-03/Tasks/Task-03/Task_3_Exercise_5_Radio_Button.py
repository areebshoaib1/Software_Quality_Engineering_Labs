
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")

    # Locate radio buttons
    male = driver.find_element(By.ID, "gender-radio-1")
    female = driver.find_element(By.ID, "gender-radio-2")

    # Select Male using its associated label
    male_label = driver.find_element(
        By.CSS_SELECTOR, "label[for='gender-radio-1']"
    )
    driver.execute_script("arguments[0].click();", male_label)

    print("After selecting Male:")
    print("Male Selected:", male.is_selected())
    print("Female Selected:", female.is_selected())

    # Select Female using its associated label
    female_label = driver.find_element(
        By.CSS_SELECTOR, "label[for='gender-radio-2']"
    )
    driver.execute_script("arguments[0].click();", female_label)

    print("\nAfter selecting Female:")
    print("Male Selected:", male.is_selected())
    print("Female Selected:", female.is_selected())

finally:
    driver.quit()
