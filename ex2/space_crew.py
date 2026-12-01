#!/usr/bin/python3

from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field, model_validator, ValidationError
from typing import List


class Rank(Enum):
    """The crew member ranks"""

    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    """Model representing the data of an alien contact

    Attributs
    ---------
    member_id : str
        The member id (length between 3 and 10)
    name : str
        The member name (length between 2 and 50)
    rank : Rank
        The member rank
    age : int
        The member age (between 18 and 80)
    specialization : str
        The member specialization (between 3 and 30)
    years_experience : int
        The member number years of exeperience number (between 0 and 50)
    is_active : bool
        If the member is active (True by default)
    """

    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank = Field()
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    """Model representing the data of a space mission

    Attributs
    ---------
    mission_id : str
        The mission id (length between 5 and 15)
    mission_name : str
        The mission name (length between 3 and 100)
    destination : str
        The mission destination (length between 3 and 50)
    launch_date : datetime
        The mission launch date
    duration_days : int
        The number of days the mission lasts
    crew : List[CrewMember]
        The mission crew members
    mission_status : str
        The mission status ('planned' by default)
    budget_millions : float
        The mission budget in millions (between 1 and 10000)
    """

    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime = Field()
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def check_space_mission(self) -> "SpaceMission":
        """Check the mission validity

        Returns
        -------
        SpaceMission
            This SpaceMission
        """

        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        commander = False
        experienced = 0
        for member in self.crew:
            if commander is False and (member.rank == Rank.CAPTAIN or
                                       member.rank == Rank.COMMANDER):
                commander = True
            if member.years_experience >= 5:
                experienced += 1
            if member.is_active is False:
                raise ValueError("All crew members must be active")
        if commander is False:
            raise ValueError("Must have at least one Commander or Captain")
        if self.duration_days > 365 and experienced < len(self.crew) / 2:
            raise ValueError("Long missions (> 365 days) need 50% experienced"
                             + " crew (5+ years)")
        return self


def main() -> None:
    """The main function of the program"""

    print("Space Mission Crew Validation")
    print("=========================================")
    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date=datetime.now(),
        duration_days=900,
        crew=[
            CrewMember(
                member_id="C001",
                name="Sarah Connor",
                rank=Rank.COMMANDER,
                age=42,
                specialization="Mission Command",
                years_experience=5,
            ),
            CrewMember(
                member_id="C002",
                name="John Smith",
                rank=Rank.LIEUTENANT,
                age=42,
                specialization="Navigation",
                years_experience=5,
            ),
            CrewMember(
                member_id="C003",
                name="Alice Johnson",
                rank=Rank.OFFICER,
                age=42,
                specialization="Engineering",
                years_experience=5,
            )
        ],
        budget_millions=2500
    )
    print("Valid mission created:")
    print("Mission:", mission.mission_name)
    print("ID:", mission.mission_id)
    print("Destination:", mission.destination)
    print("Duration:", mission.duration_days, "days")
    print(f"Budget: ${mission.budget_millions}M")
    print("Crew size:", len(mission.crew))
    print("Crew members:")
    for member in mission.crew:
        print(f"- {member.name} ({member.rank.value}) -",
              member.specialization)
    print()
    print("=========================================")
    print("Expected validation error:")
    try:
        # SpaceMission(
        #     mission_id="2024_MARS",
        #     mission_name="Mars Colony Establishment",
        #     destination="Mars",
        #     launch_date=datetime.now(),
        #     duration_days=900,
        #     crew=[
        #         CrewMember(
        #             member_id="C001",
        #             name="Sarah Connor",
        #             rank=Rank.COMMANDER,
        #             age=42,
        #             specialization="Mission Command",
        #             years_experience=5,
        #         ),
        #         CrewMember(
        #             member_id="C002",
        #             name="John Smith",
        #             rank=Rank.LIEUTENANT,
        #             age=42,
        #             specialization="Navigation",
        #             years_experience=5,
        #         ),
        #         CrewMember(
        #             member_id="C003",
        #             name="Alice Johnson",
        #             rank=Rank.OFFICER,
        #             age=42,
        #             specialization="Engineering",
        #             years_experience=5,
        #         )
        #     ],
        #     budget_millions=2500
        # )
        SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=[
                CrewMember(
                    member_id="C001",
                    name="Sarah Connor",
                    rank=Rank.CADET,
                    age=42,
                    specialization="Mission Command",
                    years_experience=5,
                ),
                CrewMember(
                    member_id="C002",
                    name="John Smith",
                    rank=Rank.LIEUTENANT,
                    age=42,
                    specialization="Navigation",
                    years_experience=5,
                ),
                CrewMember(
                    member_id="C003",
                    name="Alice Johnson",
                    rank=Rank.OFFICER,
                    age=42,
                    specialization="Engineering",
                    years_experience=5,
                )
            ],
            budget_millions=2500
        )
        # SpaceMission(
        #     mission_id="M2024_MARS",
        #     mission_name="Mars Colony Establishment",
        #     destination="Mars",
        #     launch_date=datetime.now(),
        #     duration_days=900,
        #     crew=[
        #         CrewMember(
        #             member_id="C001",
        #             name="Sarah Connor",
        #             rank=Rank.COMMANDER,
        #             age=42,
        #             specialization="Mission Command",
        #             years_experience=0,
        #         ),
        #         CrewMember(
        #             member_id="C002",
        #             name="John Smith",
        #             rank=Rank.LIEUTENANT,
        #             age=42,
        #             specialization="Navigation",
        #             years_experience=0,
        #         ),
        #         CrewMember(
        #             member_id="C003",
        #             name="Alice Johnson",
        #             rank=Rank.OFFICER,
        #             age=42,
        #             specialization="Engineering",
        #             years_experience=5,
        #         )
        #     ],
        #     budget_millions=2500
        # )
        # SpaceMission(
        #     mission_id="M2024_MARS",
        #     mission_name="Mars Colony Establishment",
        #     destination="Mars",
        #     launch_date=datetime.now(),
        #     duration_days=900,
        #     crew=[
        #         CrewMember(
        #             member_id="C001",
        #             name="Sarah Connor",
        #             rank=Rank.COMMANDER,
        #             age=42,
        #             specialization="Mission Command",
        #             years_experience=5,
        #         ),
        #         CrewMember(
        #             member_id="C002",
        #             name="John Smith",
        #             rank=Rank.LIEUTENANT,
        #             age=42,
        #             specialization="Navigation",
        #             years_experience=5,
        #         ),
        #         CrewMember(
        #             member_id="C003",
        #             name="Alice Johnson",
        #             rank=Rank.OFFICER,
        #             age=42,
        #             specialization="Engineering",
        #             years_experience=5,
        #             is_active=False
        #         )
        #     ],
        #     budget_millions=2500
        # )
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
