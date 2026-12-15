
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NCBI_API_KEY")
BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def search_pubmed(gene, drug, cancer="cancer", limit=10):

    # 1. Search for relevant papers
    query = f"{gene} AND {drug} AND {cancer}"

    search_response = requests.get(
        BASE_URL + "esearch.fcgi",
        params={
            "db": "pubmed",
            "term": query,
            "retmax": limit,
            "sort": "relevance",
            "retmode": "json",
            "api_key": API_KEY
        },
        timeout=30
    )

    search_response.raise_for_status()
    ids = search_response.json()["esearchresult"]["idlist"]

    if not ids:
        return ""

    # 2. Fetch abstracts using paper IDs
    fetch_response = requests.get(
        BASE_URL + "efetch.fcgi",
        params={
            "db": "pubmed",
            "id": ",".join(ids),
            "rettype": "abstract",
            "retmode": "text",
            "api_key": API_KEY
        },
        timeout=30
    )

    fetch_response.raise_for_status()

    return fetch_response.text


if __name__ == "__main__":
    print(search_pubmed("CDK4", "palbociclib"))
