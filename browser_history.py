"""
Browser History using Stack (Python implementation)
"""


class BrowserHistory:
    def __init__(self, homepage="home"):
        self.current = homepage
        self.back_stack = []
        self.forward_stack = []

    def visit(self, url):
        self.back_stack.append(self.current)
        self.current = url
        self.forward_stack.clear()
        print(f"Visited: {url}")

    def back(self):
        if not self.back_stack:
            print("No previous page. Already at the oldest page.")
            return
        self.forward_stack.append(self.current)
        self.current = self.back_stack.pop()
        print(f"Back -> {self.current}")

    def forward(self):
        if not self.forward_stack:
            print("No forward page available.")
            return
        self.back_stack.append(self.current)
        self.current = self.forward_stack.pop()
        print(f"Forward -> {self.current}")

    def current_site(self):
        print(f"Current website: {self.current}")
        return self.current


if __name__ == "__main__":
    browser = BrowserHistory()

    browser.visit("google.com")
    browser.visit("youtube.com")
    browser.visit("github.com")

    browser.back()
    browser.back()
    browser.forward()

    browser.current_site()