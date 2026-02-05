from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

wait = WebDriverWait(driver,10).until(EC.presence_of_all_elements_located((By.XPATH,"//input[@type='checkbox']")))


# checkbox = driver.find_elements(By.XPATH,"//input[@type='checkbox']")
print(len(checkboxes))

for i in checkboxes:
    i.click()

time.sleep(2)