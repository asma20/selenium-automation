from selenium import webdriver
from selenium.webdriver.common.by import By
import time
#ouvre chrome 
driver = webdriver.Chrome()
#va sur Google
driver.get("https://www.google.com")
#attend 10 secondes
time.sleep(10)
#affiche le titre de la page dans le terminal 
print("titre de la page :", driver.title)
#ferme le navigateur
driver.quit()