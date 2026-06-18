from pydantic import BaseModel

class PlayerOut(BaseModel):
    id: int
    ign: str
    real_name: str | None = None
    country: str | None = None
    current_team: str | None = None

    class Config:
        from_attributes = True