import time
import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
# from config import Config  # Configuration file holding credentials
from utilities.data_reader_util import read_json_data, read_csv_data, read_excel_data #

# Load/read the data from the test data files
csv_data = read_csv_data("testdata/logindata.csv")

# json data
json_data = read_json_data("testdata/logindata.json")

# Excel data
excel_data = read_excel_data("testdata/logindata.xlsx")

@pytest.mark.datadriven
@pytest.mark.parametrize("testName,email,password,expected", json_data)
def test_login_data_driven(page, testName, email, password, expected):

    # --- Page Object Initialization ---
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)

    # --- Step 1: Navigate to Login Page ---
    home_page.click_my_account()
    home_page.click_login()

    login_page.login(email, password)
    login_page.click_login()

    if expected == "success":
        expect(my_account_page.get_my_account_page_heading()).to_be_visible(timeout=3000)
    else:
        expect(login_page.get_login_error()).to_be_visible(timeout=3000)


