import time

from playwright.sync_api import Page

def test_openBrowser1(page: Page):
    page.goto("https://www.google.com")
    print("Google application is open successfully")
    time.sleep(5)


def test_openBrowser2(page: Page):
    page.goto("https://www.facebook.com")
    print("Facebook application is open successfully")
    time.sleep(5)


def test_openBrowser3(page: Page):
    page.goto("https://www.instagram.com")
    print("Instagram application is open successfully")
    time.sleep(5)
