from atproto import Client, client_utils
from dotenv import load_dotenv
import os

load_dotenv(override=True)


def main():
    client = Client()
    client.login(os.getenv("ATPRO_HANDLE"), os.getenv("ATPRO_PASSWORD"))
    posts = client.app.bsky.feed.post.list(client.me.did, limit=10)
    print(posts)
    for uri, post in posts.records.items():
        print(uri, post.text)


if __name__ == "__main__":
    main()
