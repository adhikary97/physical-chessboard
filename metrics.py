"""Display a player's Chess.com ratings and game records."""

import argparse
import json
from urllib.error import URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("username", nargs="?", default="parasadhikary")
    username = parser.parse_args().username
    url = f"https://api.chess.com/pub/player/{quote(username, safe='')}/stats"
    request = Request(url, headers={"User-Agent": "PhysicalChessboard/0.1 (Chess.com user: parasadhikary)"})
    try:
        with urlopen(request, timeout=15) as response:
            stats = json.load(response)
    except (OSError, URLError, ValueError) as error:
        parser.exit(1, f"Could not read stats for {username}: {error}\n")

    print(f"{username} | rating | wins / losses / draws")
    for mode in ("daily", "rapid", "blitz", "bullet"):
        section = stats.get(f"chess_{mode}", {})
        rating = section.get("last", {}).get("rating", "unrated")
        record = section.get("record", {})
        results = " / ".join(str(record.get(key, 0)) for key in ("win", "loss", "draw"))
        print(f"{mode}: {rating} | {results}")


if __name__ == "__main__":
    main()
