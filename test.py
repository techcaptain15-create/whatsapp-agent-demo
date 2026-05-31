from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get("https://web.whatsapp.com")

input("WhatsApp login karke dhakad chat khol lo, phir Enter dabao...")

messages = driver.find_elements(
    By.XPATH,
    '//div[contains(@class,"message-in")]//span[@dir="ltr"]'
)

if messages:
    last_message = messages[-1].text.strip().lower()
    print("Last message:", last_message)

    if last_message == "hi":
        box = driver.find_element(
            By.XPATH,
            '//div[@contenteditable="true"][@role="textbox"]'
        )

        box.click()
        box.send_keys("Namaste! Yeh mera auto-reply hai.")
        box.send_keys(Keys.ENTER)

        print("Reply bhej diya.")
    else:
        print("Last message 'hi' nahi hai.")
else:
    print("Koi message nahi mila.")

input("Band karne ke liye Enter dabao...")