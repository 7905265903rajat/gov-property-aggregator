from sqlalchemy import Column, Integer, String, DateTime
from database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    authority = Column(String)
    state = Column(String)
    city = Column(String)
    property_type = Column(String)
    price = Column(String)
    size = Column(String)
    location = Column(String)
    apply_last_date = Column(String)
    application_link = Column(String)
    details_url = Column(String)
    scraped_on = Column(DateTime)
