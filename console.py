class Console:
    def read_query(self) -> str | None:
        while True:
            query = input("Введите запрос (:выход — завершить): ").strip()
            if query == ":выход":
                return None
            if query:
                return query
            print("Введите непустой запрос.")

    def choose_article(self, articles):
        print("Выберите статью:")
        for number, article in enumerate(articles, 1):
            print(f"{number}. {article.title}")
        while True:
            text = input("Номер статьи (0 или Enter — новый запрос): ").strip()
            if text == "" or text == "0":
                return None
            try:
                number = int(text)
            except ValueError:
                number = 0
            if 1 <= number <= len(articles):
                return articles[number - 1]
            print("Введите номер из списка.")
