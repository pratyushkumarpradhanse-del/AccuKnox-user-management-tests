class AdminPage:
    def __init__(self, page):
        self.page = page
        self.admin_menu = page.get_by_text("Admin")
        self.add_button = page.get_by_role("button", name="Add")
        self.username_field = page.locator("(//input)[4]")
        self.employee_name = page.locator("//input[@placeholder='Type for hints...']")
        self.status_dropdown = page.locator("(//div[contains(@class,'select-text')])[2]")
        self.save_button = page.get_by_role("button", name="Save")
        self.search_btn = page.get_by_role("button", name="Search")
        self.delete_icon = page.locator("//i[@class='oxd-icon bi-trash']")
        self.confirm_delete = page.get_by_role("button", name="Yes, Delete")

    def goto_admin(self):
        self.admin_menu.click()

    def add_user(self, emp_name, username, password):
        self.add_button.click()
        self.employee_name.fill(emp_name)
        self.page.keyboard.press("Enter")
        self.username_field.fill(username)
        self.page.locator("(//input[@type='password'])[1]").fill(password)
        self.page.locator("(//input[@type='password'])[2]").fill(password)
        self.save_button.click()

    def search_user(self, username):
        self.page.locator("//label[text()='Username']/../following-sibling::div//input").fill(username)
        self.search_btn.click()

    def edit_user(self, new_status="Disabled"):
        edit_icon = self.page.locator("//i[@class='oxd-icon bi-pencil-fill']").first
        edit_icon.click()
        self.page.locator("(//div[contains(@class,'select-text')])[2]").click()
        self.page.get_by_text(new_status).click()
        self.save_button.click()

    def delete_user(self):
        self.page.locator("//i[@class='oxd-icon bi-trash']").first.click()
        self.confirm_delete.click()
