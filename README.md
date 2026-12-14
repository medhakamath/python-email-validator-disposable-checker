# python-email-validator-disposable-checker

Validate email syntax, verify active DNS MX mail servers, block 10,000+ disposable/throwaway email domains, and catch domain typos (`gmial.com` -> `gmail.com`) in real time.

🔗 **Get your free API key:** [Email & Lead Hygiene API on RapidAPI](https://rapidapi.com/medhakamath/api/email-lead-hygiene) *(100 free requests/month)*
* 📦 **Official Python SDK (PyPI):** [email-lead-hygiene on PyPI](https://pypi.org/project/email-lead-hygiene/0.1.0/)

## Endpoint
* **`GET /v1/verify`** — Checks address syntax, mail server records, throwaway domain lists, role accounts, and typo suggestions (`did_you_mean`).

## Features
- **Syntax Validation:** Checks standard email address formatting.
- **Live DNS MX Lookup:** Confirms whether the domain actually accepts incoming mail.
- **10,000+ Disposable Blocklist:** Detects Mailinator, 10MinuteMail, Yopmail, and temporary inbox providers.
- **Typo Detection:** Suggests fixes for common spelling mistakes (`did_you_mean`).
- **Deliverability Score:** Returns a simple `0–100` quality score for signup forms and CRM cleaning.

---

## Option 1: Quick Start with Official Python SDK (Recommended)

Install the package from PyPI:

```bash
pip install email-lead-hygiene
```
### Verify Single & Bulk Addresses in Python

```python
from email_lead_hygiene import EmailLeadHygieneClient

checker = EmailLeadHygieneClient(api_key="YOUR_KEY_HERE")
single = checker.verify("alex@gnail.com")
batch = checker.verify_bulk(["team@acme.org", "temp@yopmail.com"])
print(single, batch)
```

## Quick Start (Python)

## Option 2: Direct REST API (`requests`)

Call the verification endpoint directly without installing the wrapper:

```python
import requests

url = "https://YOUR_RAPIDAPI_HOST/v1/verify"
querystring = {"email": "rahul@gmial.com"}

headers = {
"x-rapidapi-key": "YOUR_RAPIDAPI_KEY",
"x-rapidapi-host": "YOUR_RAPIDAPI_HOST"
}

response = requests.get(url, headers=headers, params=querystring)
print(response.json())
```

## Sample Response

```json
{
"email": "rahul@gmial.com",
"is_valid_syntax": true,
"has_mx_records": true,
"is_disposable": false,
"is_free_provider": false,
"is_role_based": false,
"did_you_mean": "rahul@gmail.com",
"quality_score": 60,
"status": "typo_suspected"
}
```

MIT — Free for personal and commercial projects. Powered by [Email & Lead Hygiene on RapidAPI](https://rapidapi.com/medhakamath/api/email-lead-hygiene).
