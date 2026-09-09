from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional
import time


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(None, max_length=200)


def print_with_delay(text, delay=0.7) -> None:
    print(text)
    time.sleep(delay)


def main() -> None:
    print_with_delay("Space Station Data Validation", 1.5)
    print_with_delay("=" * 50)
    print_with_delay("Creating a Space Station", 1)
    try:
        station = SpaceStation(
            station_id="SS001",
            name="Central Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2024-01-15T10:30:00"
            )
        print_with_delay(".", 1)
        print_with_delay(".", 1)
        print_with_delay(".", 1)
        print_with_delay("Valid Station Created:", 1.5)
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        time.sleep(1)
        print("Power:", end=" ")
        time.sleep(1)
        print(f"{station.power_level}%")
        print("Oxygen:", end=" ")
        time.sleep(1)
        print(f"{station.oxygen_level}%")
        status = "Operational" if station.is_operational else "Inoperational"
        print(f"Status: {status}")
        print(f"Last Maintenance: {station.last_maintenance}")
        time.sleep(2)
        print_with_delay("\nCreating an Invalid Space Station", 3)

        defect = SpaceStation(
            station_id="SS002",
            name="First Astral Station",
            crew_size=44,
            power_level=73.5,
            oxygen_level=85.8,
            last_maintenance="2024-01-15T10:30:00"
            )
        print(defect.name)
    except ValidationError as ve:
        print("\n" + "=" * 50)
        print("Caught validation error:")
        print("=" * 50)
        for error in ve.errors():
            print(f"  {error['loc'][0]}: {error['msg']}")


if __name__ == "__main__":
    main()
