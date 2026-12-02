import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class Article:
    def __init__(self, number, title):
        self.number = number
        self.title = title


class SearchResults:
    def __init__(self, response):
        data = json.loads(response)
        if not isinstance(data, dict) or "error" in data:
            raise ValueError("Википедия сообщила об ошибке.")
        query = data.get("query")
        if not isinstance(query, dict):
            raise ValueError("В ответе нет результатов поиска.")
        self.exact = None
        pages = self.read_articles(query.get("pages", []))
        if len(pages) == 1:
            self.exact = pages[0]
        self.options = self.read_articles(query.get("prefixsearch", []))
        if not self.options:
            self.options = self.read_articles(query.get("search", []))

    def read_articles(self, rows):
        if not isinstance(rows, list):
            raise ValueError("Ожидался список статей.")
        articles = []
        for row in rows:
            if not isinstance(row, dict):
                raise ValueError("Некорректная запись о статье.")
            number = row.get("pageid")
            title = row.get("title")
            if row.get("ns") == 0 and type(number) is int and number > 0:
                if isinstance(title, str) and title.strip():
                    articles.append(Article(number, title))
        return articles


class WikipediaClient:
    def search(self, text):
        params = [
            ("action", "query"),
            ("format", "json"),
            ("formatversion", 2),
            ("list", "prefixsearch|search"),
            ("pssearch", text), ("psprofile", "fuzzy"),
            ("psnamespace", 0), ("pslimit", 5),
            ("srsearch", text), ("srnamespace", 0), ("srlimit", 5),
            ("redirects", 1),
        ]
        if "|" not in text:
            params.append(("titles", text))
        url = "https://ru.wikipedia.org/w/api.php?" + urlencode(params)
        request = Request(url)
        request.add_header(
            "User-Agent", "WikipediaConsoleSearch/1.0 (https://github.com/misgun322)"
        )
        with urlopen(request, timeout=10) as response:
            return SearchResults(response.read())
