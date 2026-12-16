"""Submit an application to HowGood's apply API as an HMAC-SHA256 signed POST request."""

import hashlib
import hmac
import json
import os

import requests
from dotenv import load_dotenv


def build_payload() -> dict:
    """Build the application payload from environment variables."""
    return {
        "name": os.environ["APPLICANT_NAME"],
        "email": os.environ["APPLICANT_EMAIL"],
        "resume": os.environ["RESUME_URL"],
        "location": os.environ["APPLICANT_LOCATION"],
        "linkedin": os.environ["LINKEDIN_URL"],
        "codeLink": os.environ["CODE_LINK"],
        "yearsPython": int(os.environ["YEARS_PYTHON"]),
        "yearsDjango": int(os.environ["YEARS_DJANGO"]),
    }


def main() -> None:
    load_dotenv()

    secret = os.environ["HOWGOOD_SECRET"]
    endpoint = os.environ["HOWGOOD_ENDPOINT"]

    body = json.dumps(build_payload())
    signature = hmac.new(secret.encode(), body.encode(), hashlib.sha256).hexdigest()

    resp = requests.post(
        endpoint,
        data=body,
        headers={
            "Content-Type": "application/json",
            "X-HMAC-Signature": signature,
        },
        timeout=10,
    )

    if not resp.ok:
        print(f"Submission failed ({resp.status_code}): {resp.text}")
        resp.raise_for_status()

    print(resp.status_code, resp.json())


if __name__ == "__main__":
    main()

# Sorry it took a few seconds to get this in after the lever application, pyenv and pip decided to get into a fistfight
# when I started testing this :)
