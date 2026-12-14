import os
from email_lead_hygiene import EmailLeadHygieneClient

API_KEY = os.getenv("RAPIDAPI_KEY", "YOUR_RAPIDAPI_KEY")
client = EmailLeadHygieneClient(api_key=API_KEY)

sample_emails = [
    "founder@stripe.com",
    "rahul@gmial.com",
    "temp@mailinator.com"
]

results = client.verify_bulk(sample_emails)
for res in results:
    print(res)
