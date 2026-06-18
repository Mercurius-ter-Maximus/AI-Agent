import os

from dotenv import load_dotenv
from google import genai


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)

    print("Fetching available models...\n")

    # Iterate through and print every model available to your key
    for model in client.models.list():
        print(model.name)


if __name__ == "__main__":
    main()
