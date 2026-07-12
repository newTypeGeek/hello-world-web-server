import pydantic


class Health(pydantic.BaseModel):
    status: str
