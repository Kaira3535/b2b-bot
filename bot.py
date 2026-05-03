from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import sqlite3

def run_bot(sms_code=None):

    driver = webdriver.Chrome()

    driver.get("https://online.ozcete.com.tr/web/login/")

    time.sleep(5)

    # login işlemleri (manuel girmen gerekebilir)

    if sms_code:
        try:
            input_sms = driver.find_element(By.NAME, "sms")
            input_sms.send_keys(sms_code)
            input_sms.send_keys(Keys.ENTER)
        except:
            pass

    time.sleep(5)

    # scroll yap
    last_height = driver.execute_script("return document.body.scrollHeight")

    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    products = driver.find_elements(By.CLASS_NAME, "product")

    data = []

    for p in products:
        try:
            code = p.find_element(By.CLASS_NAME, "code").text
            price = p.find_element(By.CLASS_NAME, "price").text
            stock = p.find_element(By.CLASS_NAME, "stock").text
            data.append((code, price, stock))
        except:
            continue

    conn = sqlite3.connect("data.db")
    c = conn.cursor()

    c.execute("CREATE TABLE IF NOT EXISTS products (code TEXT, price TEXT, stock TEXT)")

    for d in data:
        c.execute("INSERT INTO products VALUES (?, ?, ?)", d)

    conn.commit()
    conn.close()

    driver.quit()

    return data
