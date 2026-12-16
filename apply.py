import hashlib, hmac, json, requests, os
from dotenv import load_dotenv

load_dotenv()

secret = os.environ["HOWGOOD_SECRET"]
endpoint = os.environ["HOWGOOD_ENDPOINT"]

payload = {
    "name": os.environ["APPLICANT_NAME"],
    "email": os.environ["APPLICANT_EMAIL"],
    "resume": os.environ["RESUME_URL"],
    "location": os.environ["APPLICANT_LOCATION"],
    "linkedin": os.environ["LINKEDIN_URL"],
    "codeLink": os.environ["CODE_LINK"],
    "yearsPython": int(os.environ["YEARS_PYTHON"]),
    "yearsDjango": int(os.environ["YEARS_DJANGO"]),
}

body = json.dumps(payload)
signature = hmac.new(secret.encode(), body.encode(), hashlib.sha256).hexdigest()

resp = requests.post(
    endpoint,
    data=body,
    headers={
        "Content-Type": "application/json",
        "X-HMAC-Signature": signature,
    },
)
print(resp.status_code, resp.json())

# Sorry it took a few seconds to get this in after the lever application, pyenv and pip decided to get into a fistfight
# when I started testing this :)