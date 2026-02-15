import time
from selenium import webdriver
from selenium.webdriver.common.by import By

OUTPUT_FILENAME = "8ball_screenshot.png"
URL = "https://8ballpool.com"

def main():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)

    try:
        # Selenium opens and OWNS the page
        driver.get(URL)

        print("Waiting for page to load...")
        time.sleep(8)  # allow game + ads to load

        # Optional: wait until canvas exists (more robust)
        # driver.find_element(By.TAG_NAME, "canvas")

        driver.save_screenshot(OUTPUT_FILENAME)
        print(f"✅ Screenshot saved as {OUTPUT_FILENAME}")

        print("You can now inspect the image.")
        print("Close Chrome manually when done.")

        # Keep browser open for inspection
        input("Press ENTER to quit and close Chrome...")

    finally:
        driver.quit()

if __name__ == "__main__":
    main()
