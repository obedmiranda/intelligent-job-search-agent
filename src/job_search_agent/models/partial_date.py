from pydantic import BaseModel

class PartialDate(BaseModel):

    year:int
    month:int | None  = None
    day: int | None = None
    