from urllib.parse import urlencode
from urllib.request import Request, urlopen


class WikipediaClient:
    def search(self, text):
        params = [
            ("action", "query"),
            ("format", "json"),
            ("formatversion", 2),
            ("list", "search"),
            ("srsearch", text),
            ("srnamespace", 0),
            ("srlimit", 5),
        ]
        url = "https://ru.wikipedia.org/w/api.php?" + urlencode(params)
        request = Request(url)
        request.add_header(
            "User-Agent", "WikipediaConsoleSearch/1.0 (https://github.com/misgun322)"
        )
        with urlopen(request, timeout=10) as response:
            return response.read().decode("utf-8")
