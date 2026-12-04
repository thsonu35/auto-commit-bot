from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CustomerPayload(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    customer_name: str = Field(min_length=2, max_length=255)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=20)
    city: str | None = Field(default=None, max_length=100)
    country: str | None = Field(default=None, max_length=100)
    gst_number: str | None = Field(default=None, max_length=20)
    customer_type: Literal["business", "individual"]


class CustomerIngestionRequest(BaseModel):
    source_system: str = Field(min_length=2, max_length=100)
    source_record_id: str = Field(min_length=1, max_length=100)
    customer: CustomerPayload