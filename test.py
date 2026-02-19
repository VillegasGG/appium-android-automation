from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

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

    

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
print("Health Sync abierto")
wait = WebDriverWait(driver, 2)
if(open_calendar(driver, wait)):
    print("Calendario abierto")
driver.quit()