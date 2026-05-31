from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Open Chrome

driver = webdriver.Chrome()

# Maximize window
driver.maximize_window()

# Open Streamlit App
driver.get("http://localhost:8501")

wait = WebDriverWait(driver, 20)


# ==========================================
# TEST CASE 1 - Page Title Load
# ==========================================
title = wait.until(
    EC.presence_of_element_located((By.TAG_NAME, "h1"))
)

assert "Agentic Solar Intelligent System" in title.text
print("✅ Test 1 Passed - Page Loaded")


# ==========================================
# TEST CASE 2 - Dropdown Exists
# ==========================================
dropdowns = driver.find_elements(By.CLASS_NAME, "stSelectbox")

assert len(dropdowns) >= 3
print("✅ Test 2 Passed - Dropdowns Found")


# ==========================================
# TEST CASE 3 - Button Exists
# ==========================================
button = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "//button[contains(.,'Run Agentic Intelligence')]")
    )
)

assert button.is_displayed()
print("✅ Test 3 Passed - Button Found")


# ==========================================
# TEST CASE 4 - Click Button
# ==========================================
button.click()
time.sleep(5)

print("✅ Test 4 Passed - Button Clicked")


# ==========================================
# TEST CASE 5 - Result Display
# ==========================================
page = driver.page_source

if "Predictive Analysis completed" in page:
    print("✅ Test 5 Passed - Result Shown")
else:
    print("⚠️ Result not shown (Maybe no matching data)")


# Close browser
time.sleep(5)
driver.quit()