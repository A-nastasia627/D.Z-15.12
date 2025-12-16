import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
# from selenium.webdriver import Keys
# from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

BASE_URL = 'https://demoqa.com/auto-complete'
s = Service(r'./chromedriver.exe')
driver = webdriver.Chrome (service=s)
driver.maximize_window()
driver.get(BASE_URL)

type_multiple  = driver.find_element(By.ID, 'autoCompleteMultipleInput')
type_multiple.click()
type_multiple.send_keys('B')
time.sleep(1)
blue_input = driver.find_element(By.XPATH, '//div[text()="Blue"]').click()
time.sleep(1)

type_multiple.send_keys('Re')
time.sleep(1)
red_input = driver.find_element(By.XPATH, '//div[text()="Red"]').click()
time.sleep(1)

type_single  = driver.find_element(By.ID, 'autoCompleteSingleInput')
type_single.click()
type_single.send_keys('G')
time.sleep(1)
blue_input = driver.find_element(By.XPATH, '//div[text()="Green"]').click()
time.sleep(1)

driver.quit()





"""Заморозка
allow pasting 
document.addEventListener('click',()=>{
setTimeout(()=>{
debugger;
},1000);
});
"""