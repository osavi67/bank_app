from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Практика: бронирование билетов")


class BookingRequest(BaseModel):
    customer_name: str = Field(min_length=1, max_length=80)
    ticket_count: int = Field(default=1, ge=1)
    ticket_price: int = Field(gt=0)

    @field_validator("customer_name")
    @classmethod
    def validate_customer_name(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Укажи имя покупателя")
        return value


available_tickets = 5


@app.post("/booking")
def calculate_booking(booking: BookingRequest):
    if booking.ticket_count > available_tickets:
        raise HTTPException(
            status_code=400,
            detail="Недостаточно билетов",
        )

    return {
        "customer_name": booking.customer_name,
        "ticket_count": booking.ticket_count,
        "total_price": booking.ticket_count * booking.ticket_price,
    }