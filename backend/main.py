from fastapi import FastAPI
from routers import properties
from utils.scheduler import run_all_scrapers
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Gov Property Aggregator API")

# Allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include property API
app.include_router(properties.router)

# Home route
@app.get("/")
def home():
    return {"message": "Government Property Aggregator API Running"}

# Run scrapers manually
@app.get("/run-scrapers")
def run_scrapers():
    run_all_scrapers()
    return {"status": "Scrapers executed"}

# Get last updated time
@app.get("/last-updated")
def last_updated():
    return {"updated_on": "Data refreshed when scraper runs"}
