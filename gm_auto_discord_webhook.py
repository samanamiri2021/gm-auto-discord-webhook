import json
import random
import urllib.request
import urllib.error

WEBHOOK_URL = "PASTE_YOUR_DISCORD_WEBHOOK_URL_HERE"

MESSAGES = [
    "GM everyone ☀️",
    "GM builders 🚀",
    "GM legends 💙",
    "GM friends ✨",
    "GM community 🌞",
]


def send_discord_message(webhook_url: str, content: str):
    data = json.dumps({"content": content}).encode("utf-8")

    request = urllib.request.Request(
        webhook_url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request) as response:
            print(f"Message sent successfully. Status: {response.status}")
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}")
    except urllib.error.URLError as e:
        print(f"URL Error: {e.reason}")


def main():
    if "PASTE_YOUR_DISCORD_WEBHOOK_URL_HERE" in WEBHOOK_URL:
        print("Please replace WEBHOOK_URL with your real Discord webhook URL.")
        return

    message = random.choice(MESSAGES)
    print(f"Sending: {message}")
    send_discord_message(WEBHOOK_URL, message)


if __name__ == "__main__":
    main()
