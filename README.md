# HowGood Application Submission

Submits my application for the Senior Python Engineer role to HowGood's apply API
using an HMAC-SHA256 signed POST request.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then fill in your values
```

## Usage

```bash
python apply.py
```

Personal details and the signing secret are read from environment variables
(see `.env.example`) so nothing sensitive is committed.
