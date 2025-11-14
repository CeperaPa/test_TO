import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org/")

    # Ввод "Земля" в строку поиска и переход
    search_input = driver.find_element(By.NAME, "search")
    search_input.send_keys("Земля")
    search_input.send_keys(Keys.RETURN)

    # Подождать, чтобы страница загрузилась
    time.sleep(2)

    # Проверка уровня кислорода в атмосфере (может меняться в зависимости от верстки)
    # Обычно нужное значение находится в инфобоксе или в таблице
    atmosphere_section = None
    infoboxes = driver.find_elements(By.CSS_SELECTOR, ".infobox")
    text_found = False
    for infobox in infoboxes:
        if "Атмосфера" in infobox.text or "Состав атмосферы" in infobox.text:
            if "20,95 %" in infobox.text.replace("\u202f", ""):  # NBSP protection
                text_found = True
                break
            # Иногда знак процента и число могут быть разделены пробелом или другим символом
            if "20.95" in infobox.text or "20,95" in infobox.text:
                if "%" in infobox.text:
                    text_found = True
                    break

    assert text_found, "В инфобоксе не найден уровень кислорода 20,95%"
    print("тест выполнен успешно (в атмосфере земли по прежнему 20,95% кислорода)")
finally:
    driver.quit()

