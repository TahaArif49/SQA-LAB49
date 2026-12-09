
import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Intentionally incorrect assertion to demonstrate failure
        self.assertIn("Facebook", self.driver.title)

    def tearDown(self):
        # Capture screenshot if the test failed
        if hasattr(self, "_outcome"):
            result = self._outcome.result

            if result.failures or result.errors:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

                filename = f"failure_{timestamp}.png"

                self.driver.save_screenshot(filename)

                print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
