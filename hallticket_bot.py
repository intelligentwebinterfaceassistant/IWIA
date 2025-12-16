from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000")

time.sleep(2)

driver.find_element(By.NAME, "student_id").send_keys("student01")
driver.find_element(By.NAME, "password").send_keys("password123")
driver.find_element(By.TAG_NAME, "button").click()

time.sleep(3)

driver.find_element(By.LINK_TEXT, "Download Hall Ticket (PDF)").click()

time.sleep(5)

print("✅ Hall Ticket downloaded automatically")

driver.quit()
