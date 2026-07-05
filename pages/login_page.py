from playwright.sync_api import Page, expect


class LoginPage:

    URL="https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

    def __init__(self,page:Page):
        self.page=page

        # Locators
        self.username= page.locator("input[placeholder='Username']")
        self.password= page.locator("input[placeholder='Password']")
        self.login_btn=page.locator("button[type='submit']")
        self.error_msg=page.locator("//p[@class='oxd-text oxd-text--p oxd-alert-content-text']")

    def navigate_page(self):
        self.page.goto(self.URL)

    def login(self,username,password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_btn.click()

    def error_message(self):
        if self.error_msg.is_visible():
            return self.error_msg.inner_text()
        else:
            return None

    def is_dashboard_page_displayed(self):
        expect(self.page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")