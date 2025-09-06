from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
#from selenium.webdriver.firefox.service import Service
#from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.action_chains import ActionChains
import time

# === Chrome ===
driver_chrome1 = webdriver.Chrome()
driver_chrome1.get("https://web.whatsapp.com")
print("🟢 Escanea el código QR en Chrome")
WebDriverWait(driver_chrome1, 60).until(
    EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
)

driver_chrome2 = webdriver.Chrome()
driver_chrome2.get("https://web.whatsapp.com")
print("🟢 Escanea el código QR en Chrome")
WebDriverWait(driver_chrome2, 60).until(
    EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
)



# Buscar contacto y enviar mensaje
contact_name = "Alex Claro"
search_box = driver_chrome1.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
search_box.click()
search_box.send_keys(contact_name)
search_box.send_keys(Keys.ENTER)
time.sleep(3)
message_box = driver_chrome1.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
message_box.click()
mensaje = "¡Hola! Esto es un mensaje automatizado en Chrome"
actions = ActionChains(driver_chrome1)
actions.move_to_element(message_box).click()

for letra in mensaje:
    actions.send_keys(letra)
actions.send_keys(Keys.ENTER)
actions.perform()
print("✅ Mensaje enviado desde Chrome")
time.sleep(3)


# Buscar contacto y enviar mensaje
contact_name = "bisck"
search_box = driver_chrome2.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
search_box.click()
search_box.send_keys(contact_name)
search_box.send_keys(Keys.ENTER)
time.sleep(3)
message_box = driver_chrome2.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
message_box.click()
mensaje = "¡Hola! Esto es un mensaje automatizado en Chrome v2"
actions = ActionChains(driver_chrome2)
actions.move_to_element(message_box).click()

for letra in mensaje:
    actions.send_keys(letra)
actions.send_keys(Keys.ENTER)
actions.perform()
print("✅ Mensaje enviado desde Chrome")
time.sleep(3)

# Mantener navegadores abiertos
input("Presiona Enter para cerrar ambos navegadores...")
driver_chrome1.quit()
driver_chrome2.quit()

'''# === Firefox ===
service = Service(GeckoDriverManager().install())
driver_firefox = webdriver.Firefox(service=service)
driver_firefox.get("https://web.whatsapp.com")
print("🟠 Escanea el código QR en Firefox")
WebDriverWait(driver_firefox, 60).until(
    EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
)

# Buscar contacto y enviar mensaje
contact_name = "3 Osos"
search_box = driver_firefox.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
search_box.click()
search_box.send_keys(contact_name)
search_box.send_keys(Keys.ENTER)
time.sleep(3)
message_box = driver_firefox.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
message_box.click()
mensaje = "¡Hola! Esto es un mensaje automatizado en Mozilla"
actions = ActionChains(driver_firefox)
actions.move_to_element(message_box).click()

for letra in mensaje:
    actions.send_keys(letra)
actions.send_keys(Keys.ENTER)
actions.perform()

#message_box.send_keys("¡Hola! Esto es un mensaje automatizado en Mozilla")
#message_box.send_keys(Keys.ENTER)
print("✅ Mensaje enviado desde Firefox")


#driver_firefox.quit()'''