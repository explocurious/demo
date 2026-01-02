# Install these packages before running:
# pip install selenium webdriver-manager

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Step 1: Setup Chrome driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Step 2: Open a website
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    
    # Step 3: Find username and password fields and login button
    username_input = driver.find_element(By.ID, "user-name")
    password_input = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.ID, "login-button")
    
    # Step 4: Enter credentials and login
    username_input.send_keys("standard_user")
    password_input.send_keys("secret_sauce")
    login_button.click()
    
    # Step 5: Wait for page to load and print the title
    time.sleep(2)  # Just for demo; ideally use WebDriverWait
    print("Page title after login:", driver.title)
    
    # Step 6: Optional - find an element on home page and print text
    first_item = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    print("First item on inventory page:", first_item.text)

finally:
    # Step 7: Close the browser
    time.sleep(2)
    driver.quit()
