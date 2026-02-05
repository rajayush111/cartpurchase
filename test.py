from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

wait = WebDriverWait(driver, 10)

# Add first product to cart
driver.find_element(By.XPATH, "//div[@class='products']//div[1]//div[3]//button[1]").click()

# Open cart
driver.find_element(By.CLASS_NAME, "cart-icon").click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='action-block']"))).click()

# Apply promo code
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@class='promoCode']"))).send_keys("code")
driver.find_element(By.XPATH, "//button[@class='promoBtn']").click()

promo_msg = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[@class='promoInfo']")))
print(promo_msg.text)

# Place order
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Place Order']"))).click()

# Select country
country = wait.until(EC.element_to_be_clickable((By.TAG_NAME, "select")))
Select(country).select_by_visible_text("India")

# Agree to terms and proceed
wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='checkbox']"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Proceed']"))).click()
time.sleep(1)
driver.quit()
