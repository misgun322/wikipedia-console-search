from console import Console
from wikipedia import WikipediaClient


def main() -> None:
    console = Console()
    client = WikipediaClient()
    try:
        while True:
            query = console.read_query()
            if query is None:
                return
            try:
                results = client.search(query)
            except ValueError:
                print("Не удалось прочитать ответ Википедии.")
                continue
            if not results.options:
                print("Статьи не найдены.")
                continue
            article = console.choose_article(results.options)
            if article is not None:
                print(f"Вы выбрали: {article.title}")
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
