import requests
from typing import Any, Dict, List


class EmailHygieneError(Exception):
    """Raised when the Email & Lead Hygiene API returns an error."""
    pass


class EmailLeadHygieneClient:
    """Official Python wrapper for the Email & Lead Hygiene API on RapidAPI."""

    def __init__(
        self,
        api_key: str,
        host: str = "email-lead-hygiene.p.rapidapi.com",
        timeout: int = 15,
    ):
        if not api_key:
            raise ValueError("A valid RapidAPI key is required.")
        self.base_url = f"https://{host}"
        self.timeout = timeout
        self.headers = {
            "X-RapidAPI-Key": api_key,
            "x-rapidapi-host": host,
        }

    def verify(self, email: str) -> Dict[str, Any]:
        """Verify a single email address via /v1/verify."""
        if not email or not isinstance(email, str):
            raise ValueError("A valid email string is required.")

        url = f"{self.base_url}/v1/verify"
        try:
            response = requests.get(
                url=url,
                headers=self.headers,
                params={"email": email},
                timeout=self.timeout,
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            raise EmailHygieneError(
                f"API HTTP Error ({response.status_code}): {response.text}"
            ) from e
        except requests.exceptions.RequestException as e:
            raise EmailHygieneError(f"Network error connecting to RapidAPI: {e}") from e

    def verify_bulk(self, emails: List[str]) -> List[Dict[str, Any]]:
        """Validate a list of email addresses sequentially using /v1/verify."""
        return [self.verify(email) for email in emails]
