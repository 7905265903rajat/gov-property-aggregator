import requests
from bs4 import BeautifulSoup
from datetime import datetime
from database import SessionLocal
import models


def scrape_uphdb():
    url = "https://uphdb.in/fcfss"

    print("Fetching UPHDB data...")

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
    except Exception as e:
        print("Error fetching UPHDB:", e)
        return

    soup = BeautifulSoup(response.text, "html.parser")

    all_cards = soup.find_all("div", class_="col-lg-4 col-md-6")

    if not all_cards:
        print("No property cards found on UPHDB page")
        return

    db = SessionLocal()

    for card in all_cards:
        title_tag = card.find("h4")
        title = title_tag.text.strip() if title_tag else "N/A"

        details = card.find_all("li")
        city = details[0].text.strip() if len(details) > 0 else "N/A"
        type_of_property = details[1].text.strip() if len(details) > 1 else "N/A"
        size = details[2].text.strip() if len(details) > 2 else "N/A"
        price = details[3].text.strip() if len(details) > 3 else "N/A"

        new_property = models.Property(
            title=title,
            authority="UPHDB",
            state="UP",
            city=city,
            property_type=type_of_property,
            price=price,
            size=size,
            location=city,
            apply_last_date="N/A",
            application_link=url,
            details_url=url,
            scraped_on=datetime.now()
        )

        db.add(new_property)

    db.commit()
    db.close()

    print("UPHDB data saved successfully!")
