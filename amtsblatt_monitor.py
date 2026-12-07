import xml.etree.ElementTree as ET
from datetime import date, timedelta

import requests

API_URL = "https://amtsblattportal.ch/api/v1/publications/xml"


def get_publication_list(check_date):
    params = {
        "publicationStates": "PUBLISHED",
        "tenant": "shab",
        "publicationDate.start": check_date.isoformat(),
        "publicationDate.end": check_date.isoformat(),
    }

    response = requests.get(
        API_URL,
        params=params,
        headers={"Accept": "application/xml"},
        timeout=30,
    )
    response.raise_for_status()

    root = ET.fromstring(response.content)
    return root


def get_publication_details(reference_url):
    response = requests.get(
        reference_url,
        headers={"Accept": "application/xml"},
        timeout=30,
    )
    response.raise_for_status()

    return ET.fromstring(response.content)


def main():
    for check_date in [date.today(), date.today() - timedelta(days=1)]:
        print(f"Prüfe Amtsblatt-Publikationen vom {check_date.isoformat()}.")

        root = get_publication_list(check_date)

        for element in root.iter():
            if element.tag.endswith("ref"):
                reference_url = element.text

                if reference_url:
                    details = get_publication_details(reference_url)
                    print(f"Publikation geladen: {reference_url}")
