from pages.login_page import LoginPage
from pages.admin_page import AdminPage
from utils.test_data import USERNAME

def test_search_user(page):
    login = LoginPage(page)
    admin = AdminPage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    login.login("Admin", "admin123")
    admin.goto_admin()
    admin.search_user(USERNAME)

    page.wait_for_timeout(2000)
    assert page.get_by_text(USERNAME).is_visible()
