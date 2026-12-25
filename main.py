import re

import requests
import yaml

joke_url = "https://icanhazdadjoke.com"
amount_of_jokes = 5

# https://httpbin.org/#/HTTP_Methods/post_post
post_url = "https://httpbin.org/post"

voornaam = "stef peerlings"


def get_joke(url):
    """Haal 1 willekeurige joke op als dict."""
    response = requests.get(url, headers={"Accept": "application/json"}, timeout=10)
    response.raise_for_status()
    return response.json()


def get_intro(joke):
    """Geef de eerste 20 tekens van de joke terug met regex."""
    return re.match(r".{0,20}", joke, re.DOTALL).group()


def collect_jokes(url, amount):
    """Verzamel het gevraagde aantal jokes in een lijst."""
    jokes = []
    for _ in range(amount):
        data = get_joke(url)
        jokes.append(
            {
                "intro": get_intro(data["joke"]),
                "joke": data["joke"],
                "id": data["id"],
            }
        )
    return jokes


def post_name(url, naam):
    """Post de naam en geef het antwoord terug."""
    response = requests.post(url, data={"naam": naam}, timeout=10)
    response.raise_for_status()
    return response


def main():
    jokes = collect_jokes(joke_url, amount_of_jokes)
    print(yaml.dump({"jokes": jokes}, sort_keys=False, allow_unicode=True))

    response = post_name(post_url, voornaam)
    print(response.text)
    ip_adres = response.json()["origin"]
    print(f"Mijn ip adres is: {ip_adres}")


if __name__ == "__main__":
    main()
