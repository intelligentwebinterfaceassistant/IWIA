from selenium import webdriver
from selenium.webdriver.common.by import By
import time, json

# Read selected subjects from chatbot
with open("subjects.json", "r") as f:
    subjects = json.load(f)

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000")

time.sleep(2)

# Login (demo credentials)
driver.find_element(By.NAME, "student_id").send_keys("student01")
driver.find_element(By.NAME, "password").send_keys("password123")
driver.find_element(By.TAG_NAME, "button").click()

time.sleep(4)

# Select subjects automatically
for subject in subjects:
    try:
        driver.find_element(By.ID, subject).click()
    except:
        print(f"Subject not found: {subject}")

time.sleep(2)

# Click Register button
driver.find_element(By.ID, "registerBtn").click()

time.sleep(4)
driver.quit()
