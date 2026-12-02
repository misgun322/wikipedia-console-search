from http.client import HTTPException

from browser import ArticleBrowser
from console import Console
from wikipedia import WikipediaClient


def main():
    console = Console()
    client = WikipediaClient()
    browser = ArticleBrowser()
    try:
        while True:
            text = console.read_query()
            if text is None:
                break
            try:
                results = client.search(text)
            except (OSError, HTTPException):
                print("Не удалось связаться с Википедией.")
                continue
            except ValueError:
                print("Не удалось прочитать ответ Википедии.")
                continue

            if results.exact is not None:
                print(f"Открываю: {results.exact.title}")
                browser.open_article(results.exact)
            elif results.options:
                article = console.choose_article(results.options)
                if article is not None:
                    browser.open_article(article)
            else:
                print("Статьи не найдены. Открываю поиск Википедии.")
                browser.open_search(text)
    except (EOFError, KeyboardInterrupt):
        print()
    print("Работа завершена.")


if __name__ == "__main__":
    main()
