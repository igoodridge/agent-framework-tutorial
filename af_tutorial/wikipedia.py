import json
from typing import Annotated
from urllib.parse import urlencode

import requests

WIKIPEDIA_BASE_API_URL = "http://en.wikipedia.org/w/api.php"


def get_topk_wikipedia_pageids_for_subject(subject: str, top_k: int) -> list[int]:
    """
    Get the top wikipedia pages matching a given subject by quering the wikipedia API.

    :param subject: The subject which we want to find wikipedia pages for
    :param top_k: How many pages we want to return
    :return: list of pageids for top_k wikipedia pages
    """
    params = {
        "action": "query",
        "list": "search",
        "srsearch": subject,
        "format": "json"
    }
    query = f"{WIKIPEDIA_BASE_API_URL}?{urlencode(params)}"
    response = requests.get(query)
    content = json.loads(response.content.decode("utf-8"))
    return list(map(lambda x: x["pageid"], content["query"]["search"][0:top_k]))


def get_wikipedia_content(page_ids: list[int]) -> list[str]:
    """
    Get the content as extracted text from a list of wikipedia page ids

    :param page_ids: list of page ids to get text for
    :return: List of text from the given wikipedia pages matching page_ids
    """
    content = []
    for page_id in page_ids:
        params = {
            "action": "query",
            "prop": "extracts",
            "pageids": page_id,
            "format": "json"
        }
        query = f"{WIKIPEDIA_BASE_API_URL}?{urlencode(params)}&explaintext&exintro"
        response = requests.get(query)
        extracted_text = json.loads(response.content.decode("utf-8"))["query"]["pages"][str(page_id)]["extract"]
        content.append(extracted_text)
    return content


def query_wikipedia(subject: Annotated[str, "The subject that we want text information for on wikipedia"]) -> list[
    str]:
    page_ids = get_topk_wikipedia_pageids_for_subject(subject, top_k=1)
    content = get_wikipedia_content(page_ids)
    return content
