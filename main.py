from console import Console


def main() -> None:
    try:
        query = Console().read_query()
    except (EOFError, KeyboardInterrupt):
        print()
        return
    if query is not None:
        print(f"Поисковый запрос: {query}")


if __name__ == "__main__":
    main()
