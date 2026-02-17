import random
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

COOKIE_GAME_URL = "https://ozh.github.io/cookieclicker/"
WAIT_TIME = 5
CURRENT_TIME = time.time()

driver.get(COOKIE_GAME_URL)

# waiting for page to load
sleep(3)

eng_lang_button = driver.find_element(By.ID, "langSelect-EN")
eng_lang_button.click()

# wait for page to load
sleep(3)

# accepting the cookie button
web_cookie_link = driver.find_element(By.CLASS_NAME, "cc_btn_accept_all")
web_cookie_link.click()

# waiting for all elements in the page to load
sleep(3)

big_cookie_button = driver.find_element(By.ID, "bigCookie")
big_cookie_button.click()

store_products_tags = driver.find_elements(By.CSS_SELECTOR, "#products .product")

def get_unlocked_products():
    return [product_tag for product_tag in store_products_tags if "unlocked" in product_tag.get_attribute("class")]

def get_cookies_number():
    cookies_tag = driver.find_element(By.ID, "cookies")
    cookies_number = int(cookies_tag.text.split(" ")[0].replace(",", ""))
    return cookies_number

number_of_cookies = get_cookies_number()

time_to_purchase = CURRENT_TIME + WAIT_TIME
after_two_mins = CURRENT_TIME + 2 * 60

while True and time.time() < after_two_mins:
    big_cookie_button.click()
    unlocked_products = get_unlocked_products()
    if time.time() > time_to_purchase:
        # deciding whether to make purchase in this round
        make_purchase = random.choice([True, False])
        if make_purchase:
            print("Purchase time...")
            time.sleep(WAIT_TIME)
            # checking for available products
            # if unlocked product is available the most expensive on is purchased
            if len(unlocked_products) > 0:
                unlocked_products[-1].click()
        else:
            print("No purchase")
        time_to_purchase = time.time() + WAIT_TIME

    # updating the number of cookies
    number_of_cookies = get_cookies_number()

cookies_per_second_tag = driver.find_element(By.ID, "cookiesPerSecond")
print("Number of cookies per second: ", cookies_per_second_tag.text)
driver.quit()