class DeviceConfigPage:

    def __init__(self, page):
        self.page = page

    def change_hostname(self):

        # Click Device Config
        self.page.locator("[data-nav='device-config']").click()



        # Fill Configuration Name
        self.page.locator("input[id='cfgName']").fill("Change_Hostname")

        # Description
        self.page.locator("textarea[id='cfgDescription']").fill(
            "Change hostname on device"
        )

        # Next
        self.page.get_by_role("button", name="Next").click()

        # Select Device
        self.page.fill("#cfgDeviceName", "NCS2K")

        self.page.get_by_role("button", name="Next").click()

        # Commands
        self.page.locator("textarea[id='cfgScript']").fill(
            "hostname MSCTECHNOLOGIES"
        )

        self.page.get_by_role("button", name="Next").click()


        self.page.get_by_role("button", name="Push config").click()
