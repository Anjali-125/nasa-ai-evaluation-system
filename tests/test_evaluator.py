
import json


def get_nasa_title(date):
    with open("data/nasa_reference_data.json", "r", encoding="utf-8") as file:
        nasa_data = json.load(file)

    for record in nasa_data:
        if record["date"] == date:
            return record["title"]

    return None


# Test 1: Check whether NASA title is correct
def test_nasa_title():
    title = get_nasa_title("2026-12-31")
    assert title == "A Year of Launches"


# Test 2: Check whether an existing date returns a title
def test_nasa_date_exists():
    title = get_nasa_title("2026-12-31")
    assert title is not None


# Test 3: Check whether a missing date returns None
def test_missing_date():
    title = get_nasa_title("1900-01-01")
    assert title is None
