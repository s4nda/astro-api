from pydantic import BaseModel, Field
from datetime import datetime

class NatalChartRequest(BaseModel):
    name: str = Field(..., title="Name", description="Name of the person")
    birthday: str = Field(..., title="Birthday", description="Date and time of birth in ISO 8601 format (YYYY-MM-DDTHH:MM:SS)")
    birthplace: str = Field(..., title="Birthplace", description="Place of birth")

    @classmethod
    def validate_birthday(cls, values):
        birthday = values.get("birthday")
        if birthday:
            try:
                birth_date = datetime.fromisoformat(birthday)
                if birth_date >= datetime.now():
                    raise ValueError("Birthday must be in the past.")
            except ValueError:
                raise ValueError("Birthday must be in ISO 8601 format (YYYY-MM-DDTHH:MM:SS)")
        return values

    class Config:
        @staticmethod
        def schema_extra(schema, model):
            if "birthday" in schema.get("properties", {}):
                schema["properties"]["birthday"]["examples"] = ["2000-01-01T12:00:00"]