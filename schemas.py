from pydantic import BaseModel, Field, field_validator


class EmployeeFull(BaseModel):
    id: int
    last_name: str
    first_name: str
    patronymic: str | None
    model_config = { "from_attributes": True }