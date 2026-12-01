#!/usr/bin/python3

from datetime import datetime
from pydantic import BaseModel, Field, ValidationError
from typing import Optional


class SpaceStation(BaseModel):
    """Model representing the data of a space station

    Attributs
    ---------
    station_id : str
        The station id (length between 3 and 10)
    name : str
        The station name (length between 1 and 50)
    crew_size : int
        The crew size (between 1 and 20)
    power_level : float
        The station power level (between 0 and 100 percents)
    oxygen_level : float
        The station oxygen level (between 0 and 100 percents)
    last_maintenance : datetime
        The station last maintenance time
    is_operational : bool
        If the station is operational (True by default)
    notes : Optional[str]
        The station notes (empty by default)
    """

    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime = Field()
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(max_length=200, default="")


def main() -> None:
    """The main function of the program"""

    print("Space Station Data Validation")
    print("========================================")
    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime.now()
    )
    print("Valid station created:")
    print("ID:", station.station_id)
    print("Name:", station.name)
    print("Crew:", station.crew_size, "people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print("Status:", ("Operational" if station.is_operational else
                      "Not operational"))
    print()
    print("========================================")
    print("Expected validation error:")
    try:
        SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=73,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now()
        )
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
