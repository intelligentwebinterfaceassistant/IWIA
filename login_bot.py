from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time, json

# Load login credentials
with open("login.json", "r") as f:
    data = json.load(f)

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000")

time.sleep(3)

# Find fields safely
student_input = driver.find_element(By.NAME, "student_id")
password_input = driver.find_element(By.NAME, "password")

student_input.clear()
student_input.send_keys(data["id"])

password_input.clear()
password_input.send_keys(data["password"])

time.sleep(1)

# Press Enter instead of clicking button (more reliable)
password_input.send_keys(Keys.RETURN)

time.sleep(5)
driver.quit()
