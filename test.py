from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy

from datetime import datetime
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "Android"
options.automation_name = "UiAutomator2"
options.no_reset = True
options.app_package = "nl.appyhapps.healthsync"
options.app_activity = "nl.appyhapps.healthsync.MainActivity"



def open_calendar(driver, wait):
    try:
        # Esperar elemento del estado
        
        status_element = wait.until(
            EC.presence_of_element_located(
                (By.ID, "nl.appyhapps.healthsync:id/text_sync_status")
            )
        )

        if "OK" in status_element.text:
            print("Click more options")

            more_options = driver.find_element(
                By.XPATH,
                '//android.widget.ImageView[@content-desc="More options"]'
            )
            more_options.click()

            wait.until(
                EC.element_to_be_clickable(
                    ("-android uiautomator",
                    'new UiSelector().text("Resync for specific day")')
                )
            ).click()

            return True

    except TimeoutException:
        print("Error en el estado")
        return False

def change_month(driver, target_month):

    while True:
        header = driver.find_element(By.ID, "android:id/date_picker_header_date")
        current_text = header.text  

        month_abbr = current_text.split(", ")[1].split()[0]  
        current_month = datetime.strptime(month_abbr, "%b").month

        print(f"Current month: {current_month}, Target month: {target_month}")

        if current_month == target_month:
            break
        elif current_month < target_month:
            driver.find_element(By.ID, "android:id/next").click()
            driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("1")').click()
        else:
            driver.find_element(By.ID, "android:id/prev").click()
            driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("1")').click()

        time.sleep(1)


def select_date(driver, wait, date):
    year, month, day = date.split("-")
    print(f"Seleccionando fecha: {date}")
    try:
        driver.find_element(By.ID, "android:id/date_picker_header_year").click()
        driver.find_element(
            "-android uiautomator",
            f'new UiScrollable(new UiSelector().scrollable(true))'
            f'.scrollTextIntoView("{year}")'
        ).click()

        change_month(driver, int(month))
        
        driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiSelector().text("{int(day)}")'
        ).click()

        driver.find_element(By.ID, "android:id/button1").click()

        time.sleep(1)

        driver.find_element(By.ID, "android:id/button1").click()

    except TimeoutException:
        print("Error al seleccionar la fecha")
        return False
    

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
print("Health Sync abierto")
wait = WebDriverWait(driver, 2)
if(open_calendar(driver, wait)):
    print("Calendario abierto")
    select_date(driver, wait, "2025-03-15")
driver.quit()