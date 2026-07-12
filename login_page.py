class LoginPage:

    def __init__(self, page):
        self.page = page

    def login(self, username, password):

        self.page.locator("#username").fill(username)

        self.page.locator("#password").fill(password)

        self.page.get_by_role("button", name="Login").click()

        # Wait until dashboard is loaded
        self.page.wait_for_load_state("networkidle")

        self.page.locator("[data-nav='device-config']").wait_for(state="visible")