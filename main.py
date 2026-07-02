from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

options=Options()
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_argument("window-size=1920x1080")
options.add_argument("disable-gpu")
options.add_argument("window-position=0,-1080")
options.add_experimental_option("detach",True)

driver =webdriver.Chrome(options=options)


driver.get("https://duckduckgo.com/")
time.sleep(100)
print(driver.title)

