import requests

BASE_URL = "https://jsonmock.hackerrank.com/api"
REQUEST_TIMEOUT = 10


def _fetch_user_about(session: requests.Session, author: str) -> list[str]:
    """Fetch the non-empty 'about' entries for the given author."""

    response = session.get(
        f"{BASE_URL}/article_users",
        params={"username": author},
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()

    bios = []
    for user in response.json().get("data", []):
        about = user.get("about")
        if about:
            bios.append(about)

    return bios


def _fetch_article_titles(session: requests.Session, author: str) -> list[str]:
    """Fetch all the paginated article titles or story titles for given author."""

    titles = []
    current_page = 1
    total_pages = 1

    while current_page <= total_pages:
        response = session.get(
            f"{BASE_URL}/articles",
            params={"author": author, "page": current_page},
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        payload = response.json()

        total_pages = payload.get("total_pages", 1)

        for article in payload.get("data", []):
            title = article.get("title") or article.get("story_title")
            if title:
                titles.append(title)

        current_page += 1

    return titles


def getAuthorHistory(author: str) -> list[str]:
    """Return an author's bio followed by all their article titles."""
    if not author:
        return []

    history = []

    with requests.Session() as session:
        history = _fetch_user_about(session, author)
        history.extend(_fetch_article_titles(session, author))

    return history


if __name__ == "__main__":
    for test_author in ["epaga", "saintamh", "WisNorCan", "notrealuser"]:
        result = getAuthorHistory(test_author)
        print(f"Author - '{test_author}' : {len(result)}")
        for entry in result:
            print(f"- {entry}")
