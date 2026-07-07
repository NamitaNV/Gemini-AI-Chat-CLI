import argparse
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()


def parse_args():
    parser = argparse.ArgumentParser(description="Send a prompt to the Gemini API.")
    parser.add_argument(
        "--message",
        default="What did Einstein invent before his death?",
        help="The message to send to the model.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set.")

    client = genai.Client(api_key=api_key)

    try:
        response = client.interactions.create(
            model="gemini-3.5-flash",  # or "gemini-2.5-flash", etc.
            input=args.message,
        )
        print(response.output_text)
    except Exception as e:
        print("Error:", e)
        if hasattr(e, "response"):
            print("Response body:", e.response.text if hasattr(e.response, "text") else e.response)


if __name__ == "__main__":
    main()