from selenium import webdriver
import time

# 1. Launch Chrome and open a website
driver = webdriver.Chrome()
driver.get("https://www.python.org")
time.sleep(2)

# 2. Store the page title before refresh
title_before = driver.title
print("Title Before Refresh:", title_before)

# 3. Refresh the page
driver.refresh()
time.sleep(2)

# 4. Store the page title after refresh
title_after = driver.title
print("Title After Refresh:", title_after)

# 5. Compare the two titles
# 6. Print whether the title remained the same
if title_before == title_after:
    print("Title remained the same: Yes")
else:
    print("Title remained the same: No")

# 7. Close the browser
driver.quit()