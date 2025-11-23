from pydantic import BaseModel

class PropertySchema(BaseModel):
    title: str
    authority: str
    state: str
    city: str
    property_type: str
    price: str
    size: str
    location: str
    apply_last_date: str
    application_link: str
    details_url: str

    class Config:
        orm_mode = True
