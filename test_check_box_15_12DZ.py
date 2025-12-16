import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
# from selenium.webdriver import Keys
# from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

BASE_URL = 'https://demoqa.com/checkbox'
s = Service(r'./chromedriver.exe')
driver = webdriver.Chrome (service=s)
driver.maximize_window()
driver.get(BASE_URL)
wait = WebDriverWait(driver, 10)

parent_span = './ancestor::span[@class="rct-text"]'

home_span = driver.find_element(By.XPATH, '//span[text()="Home"]')
home = home_span.find_element(By.XPATH, parent_span)
home_button = home.find_element(By.TAG_NAME, 'button').click()
time.sleep(2)

desktop_span = driver.find_element(By.XPATH, '//span[text()="Desktop"]')
desktop = desktop_span.find_element(By.XPATH, parent_span)
desktop_button = desktop.find_element(By.TAG_NAME, 'button').click()
time.sleep(2)

note_span = driver.find_element(By.XPATH, '//span[text()="Notes"]').click()
time.sleep(2)

document_span = driver.find_element(By.XPATH, '//span[text()="Documents"]')
document = document_span.find_element(By.XPATH, parent_span)
document_button = document.find_element(By.TAG_NAME, 'button').click()
time.sleep(2)

office_span = driver.find_element(By.XPATH, '//span[text()="Office"]')
office = office_span.find_element(By.XPATH, parent_span )
office_button = office.find_element(By.TAG_NAME, 'button').click()
time.sleep(2)

public_span = driver.find_element(By.XPATH, '//span[text()="Public"]').click()

downloads_span = driver.find_element(By.XPATH, '//span[text()="Downloads"]')
downloads = downloads_span.find_element(By.XPATH, parent_span)
downloads_button = downloads.find_element(By.TAG_NAME, 'button').click()
downloads_span = driver.find_element(By.XPATH, '//span[text()="Downloads"]').click()
time.sleep(2)

home_button = home.find_element(By.TAG_NAME, 'button').click()
time.sleep(3)
driver.quit()



