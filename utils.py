from atproto import Client, client_utils
from dotenv import load_dotenv
import os

load_dotenv(override=True)


def main():
    client = Client()
    profile = client.login(os.getenv("ATPRO_HANDLE"), os.getenv("ATPRO_PASSWORD"))
    print("Welcome,", profile)

    text = (
        client_utils.TextBuilder()
        .text("Hello World from ")
        .link("Python SDK", "https://atproto.blue")
    )
    post = client.send_post(text)
    client.like(post.uri, post.cid)


if __name__ == "__main__":
    main()
