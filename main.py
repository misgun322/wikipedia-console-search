from console import Console
from wikipedia import WikipediaClient


def main() -> None:
    try:
        query = Console().read_query()
    except (EOFError, KeyboardInterrupt):
        print()
        return
    if query is not None:
        print(f"Поисковый запрос: {query}")
        print(WikipediaClient().search(query))


if __name__ == "__main__":
    main()
