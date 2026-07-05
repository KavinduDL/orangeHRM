from pages.login_page import LoginPage
import pytest
import json

file=open("data/users.json", "r")
login_details = json.load(file)


@pytest.mark.parametrize(
    "username,password,type",
    [
        (data["username"], data["password"], data["type"])
        for data in login_details
    ]
)

def test_login(username, password, type,page):
    login = LoginPage(page)

    login.navigate_page()
    login.login(username, password)

    # ---------------- Validation ---------------- #
    if type == "valid":
        login.is_dashboard_page_displayed()
    else:
        login.error_message()


