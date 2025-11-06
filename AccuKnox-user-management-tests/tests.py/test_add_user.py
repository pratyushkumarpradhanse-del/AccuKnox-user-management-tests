from pages.login_page import LoginPage
from pages.admin_page import AdminPage
from utils.test_data import EMP_NAME, USERNAME, PASSWORD

def test_add_user(page):
    login = LoginPage(page)
    admin = AdminPage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    login.login("Admin", "admin123")
    admin.goto_admin()
    admin.add_user(EMP_NAME, USERNAME, PASSWORD)

    page.wait_for_timeout(3000)
    assert page.get_by_text(USERNAME).is_visible()
