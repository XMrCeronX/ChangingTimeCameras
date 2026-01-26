from datetime import datetime, date
from time import sleep

from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.support.wait import WebDriverWait
from soupsieve.css_types import pickle_register

from config import Config
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from selenium import webdriver
from selenium.webdriver.common.by import By


def print_iframes(driver, print_all_attrs=False):
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    for iframe in iframes:
        print()
        print(f"🔍 IFRAME #{iframe.id}:")

        # # Получить ВСЕ возможные атрибуты
        # all_attrs = iframe.get_attribute("outerHTML")
        # print(f"  Полный HTML: {all_attrs[:500]}...\n")

        # Основные атрибуты
        common_attrs = [
            'id', 'name', 'src', 'scrolling', 'class', 'title'
        ]

        for attr in common_attrs:
            value = iframe.get_attribute(attr) or "НЕТ"
            if value != "НЕТ":
                print(f"  {attr}='{value}'")

        if print_all_attrs:
            custom_attrs = iframe.get_property("attributes")
            print(custom_attrs)

        print()


def create_driver():
    options = Options()
    options.add_argument('--auto-open-devtools-for-tabs')

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver


def change_time_camera(driver, wait, url):
    try:
        print(f'Start: {url}')
        # now = datetime.now()
        driver.get(url)
        # new_time = datetime.now()
        # print(new_time - now)

        # 1 вход

        input_password = wait.until(EC.element_to_be_clickable((By.ID, "txtPassword")))
        input_password.send_keys(Config.standard_password)

        btn_login = wait.until(EC.element_to_be_clickable((By.ID, "btnLogin")))
        btn_login.click()

        # 2 подтверждениe (ОК)

        try:
            btn_ok = wait.until(EC.element_to_be_clickable((By.ID, "btnOK")))
            btn_ok.click()
        except Exception:
            print('Ошибка на стадии проверки')

        # 3 вошедший в систему

        mu_cfg_home = wait.until(EC.element_to_be_clickable((By.ID, "mu_cfgHome")))
        mu_cfg_home.click()

        # 4 список настроек

        iframe = wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "mainFrame")))
        element = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[menu_id="timeSet"]')))
        element.click()

        driver.get(Config.page_5)

        # 5 настройка времени

        # print_iframes(driver)

        mainFrame = wait.until(EC.element_to_be_clickable((By.ID, "mainFrame")))
        driver.switch_to.frame(mainFrame)

        configRightFrame = wait.until(EC.element_to_be_clickable((By.ID, "configRightFrame")))
        driver.switch_to.frame(configRightFrame)

        label_sync_computer_time = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "label[lk='syncComputerTime']")))
        label_sync_computer_time.click()

        # ввод даты и времени
        txtCtDate = driver.find_element(By.ID, "txtCtDate")
        txtCtDate.clear()
        txtCtTime = driver.find_element(By.ID, "txtCtTime")
        txtCtTime.clear()

        now = datetime.now()
        formatted_date = now.strftime("%Y-%m-%d")
        formatted_time = now.strftime("%H:%M:%S")

        # print(f'formatted_date={formatted_date}')  # 2026-01-21
        txtCtDate.send_keys(formatted_date)

        # print(f'formatted_time={formatted_time}')  # 15:33:12 (пример для текущего времени)
        txtCtTime.send_keys(formatted_time)

        btnSave = wait.until(EC.element_to_be_clickable((By.ID, "btnSave")))
        btnSave.click()

        print(f'END: {url}')
    except Exception as err:
        print(f'Error: {err}')


if __name__ == '__main__':
    driver = create_driver()
    wait = WebDriverWait(driver, Config.web_driver_wait)

    change_time_camera(driver, wait, Config.start_url)
