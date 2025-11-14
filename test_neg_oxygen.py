import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# Отрицательный (негативный) тест — проверяем, что для неверного значения тест упадет
driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org/")

    # Ввод "Земля" в строку поиска и переход
    search_input = driver.find_element(By.NAME, "search")
    search_input.send_keys("Земля")
    search_input.send_keys(Keys.RETURN)

    time.sleep(2)

    # Проверка НЕНАХОЖДЕНИЯ несуществующего процента кислорода (например, 50,00%)
    infoboxes = driver.find_elements(By.CSS_SELECTOR, ".infobox")
    text_found = False
    for infobox in infoboxes:
        if "Атмосфера" in infobox.text or "Состав атмосферы" in infobox.text:
            if "50,00 %" in infobox.text.replace("\u202f", ""):  # NBSP protection
                text_found = True
                break
            if "50.00" in infobox.text or "50,00" in infobox.text:
                if "%" in infobox.text:
                    text_found = True
                    break

    assert not text_found, "Ошибка: в инфобоксе найден некорректный уровень кислорода 50,00%"
    print("Отрицательный тест успешен — некорректный уровень кислорода не найден")
finally:
    driver.quit()