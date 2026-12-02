import webbrowser
from urllib.parse import urlencode


WIKI_PAGE = "https://ru.wikipedia.org/w/index.php"


class ArticleBrowser:
    def open_article(self, article):
        self.open_url(f"{WIKI_PAGE}?curid={article.number}")

    def open_search(self, text):
        params = urlencode([("title", "Special:Search"), ("search", text)])
        self.open_url(f"{WIKI_PAGE}?{params}")

    def open_url(self, url):
        try:
            if webbrowser.open(url, new=2):
                return
        except (OSError, webbrowser.Error):
            pass
        print(f"Откройте ссылку вручную: {url}")
