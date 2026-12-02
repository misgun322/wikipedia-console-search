import webbrowser


class ArticleBrowser:
    def open_article(self, article):
        url = f"https://ru.wikipedia.org/w/index.php?curid={article.number}"
        try:
            if webbrowser.open(url, new=2):
                return
        except (OSError, webbrowser.Error):
            pass
        print(f"Откройте ссылку вручную: {url}")
