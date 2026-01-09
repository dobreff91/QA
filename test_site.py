from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://example.com")

# Проверяем, что на странице есть текст "Example Domain"
body_text = driver.find_element(By.TAG_NAME, "h1").text
assert "Example Domain" in body_text, f"Unexpected text: {body_text}"

print("Тест пройден!")

driver.quit()
