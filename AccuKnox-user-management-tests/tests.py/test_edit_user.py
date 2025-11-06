from pages.login_page import LoginPage
from pages.admin_page import AdminPage
from utils.test_data import USERNAME


def test_edit_user(page):
    # Initialize page objects
    login = LoginPage(page)
    admin = AdminPage(page)

    # Navigate to login page
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Perform login
    login.login("Admin", "admin123")

    # Navigate to Admin → User Management
    admin.goto_admin()

    # Search and edit the user
    admin.search_user(USERNAME)
    admin.edit_user(new_status="Disabled")

    # Wait for update to reflect
    page.wait_for_timeout(3000)

    # Verify the change
    assert page.get_by_text("Disabled").is_visible(), "User status not updated to Disabled"

