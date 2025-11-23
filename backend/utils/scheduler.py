from scrapers.uphdb_scraper import scrape_uphdb
import threading
import time

def run_all_scrapers():
    print("Running UPHDB scraper...")
    scrape_uphdb()
    print("Scraper completed!")

def auto_refresh():
    while True:
        run_all_scrapers()
        print("Waiting 6 hours for next refresh...")
        time.sleep(21600)  # 6 hours (60*60*6)

# Run auto-refresh in background thread
threading.Thread(target=auto_refresh, daemon=True).start()
