from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel

class Person(BaseModel):
    name: str
    address: Optional[str] = None
    age: Optional[int] = None
    contact: Optional[str] = None
    arrested: Optional[bool] = None
    arrest_date: Optional[datetime] = None

class ItemSeized(BaseModel):
    item: str
    value: float
    description: Optional[str] = None

class Narrative(BaseModel):
    date: str
    time: str
    location: str
    narrative: str

class CaseCreate(BaseModel):
    fir_number: str
    police_station: str
    victim: Person
    accused: List[Person]
    witnesses: Optional[List[Person]] = []
    incident: Narrative
    items_seized: Optional[List[ItemSeized]] = []
    officer: Person
