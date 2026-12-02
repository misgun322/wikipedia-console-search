class Console:
    def read_query(self) -> str | None:
        while True:
            query = input("Введите запрос (:выход — завершить): ").strip()
            if query == ":выход":
                return None
            if query:
                return query
            print("Введите непустой запрос.")
