import os
import requests
from playwright.sync_api import sync_playwright

def wait_for_manual_login(page, url):
    page.goto(url, wait_until="networkidle")
    input("Complete login/MFA in the browser, then press Enter: ")

def main(): 
    # username = os.getenv("I_USER")
    # pwd = os.getenv("I_PWD")
    PACS_url = os.getenv("PACS_URL")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        wait_for_manual_login(page, PACS_url)

        # authenticated work starts here
        page.goto(PACS_url, wait_until="networkidle")
        
        cookies = context.cookies()  # Get cookies after login
        print("Cookies after login:")
        for c in cookies:
            print(c["name"], c["domain"])
            if c["name"] == "SESSION-SWL":
                print("name:", c["name"])
                print("domain:", c["domain"])
                print("value:", c["value"])
        input("pause: ")
        browser.close()


if __name__ == "__main__":
    main()