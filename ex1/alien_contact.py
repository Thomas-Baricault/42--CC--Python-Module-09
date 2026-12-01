#!/usr/bin/python3

from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field, model_validator, ValidationError
from typing import Optional


class ContactType(Enum):
    """The contact types"""

    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    """Model representing the data of an alien contact

    Attributs
    ---------
    contact_id : str
        The contact id (length between 5 and 15)
    timestamp : datetime
        The timestamp when the contact occurred
    location : str
        The location where the contact occurred (length between 3 and 100)
    contact_type : ContactType
        The type of contact
    signal_strength : float
        The contact signal strength (between 0 and 100)
    duration_minutes : int
        The duration of the contact in minutes (between 1 and 1440)
    witness_count : int
        The number of witness
    message_received : Optional[str]
        The message received if there is one (empty by default)
    is_verified : bool
        If the contact was verified (False by default)
    """

    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime = Field()
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType = Field()
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(max_length=500, default="")
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def check_alien_contact(self) -> "AlienContact":
        """Check the contact validity

        Returns
        -------
        AlienContact
            This AlienContact
        """

        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'"
                             + " (Alien Contact)")
        if (self.contact_type == ContactType.PHYSICAL and
                self.is_verified is False):
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC and
                self.witness_count < 3):
            raise ValueError("Telepathic contact requires at least 3"
                             + " witnesses")
        if self.signal_strength > 7 and self.message_received == "":
            raise ValueError("Strong signals (> 7.0) should include received"
                             + " messages")
        return self


def main() -> None:
    """The main function of the program"""

    print("Alien Contact Log Validation")
    print("======================================")
    contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime.now(),
        location="Area 51, Nevada",
        contact_type=ContactType.RADIO,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli"
    )
    print("Valid contact report:")
    print("ID:", contact.contact_id)
    print("Type:", contact.contact_type.value)
    print("Location:", contact.location)
    print(f"Signal: {contact.signal_strength}/10")
    print("Duration:", contact.duration_minutes, "minutes")
    print("Witnesses:", contact.witness_count)
    print("Message:", contact.message_received)
    print()
    print("======================================")
    print("Expected validation error:")
    try:
        # AlienContact(
        #     contact_id="C_2024_001",
        #     timestamp=datetime.now(),
        #     location="Area 51, Nevada",
        #     contact_type=ContactType.RADIO,
        #     signal_strength=8.5,
        #     duration_minutes=45,
        #     witness_count=5,
        #     message_received="Greetings from Zeta Reticuli"
        # )
        # AlienContact(
        #     contact_id="AC_2024_001",
        #     timestamp=datetime.now(),
        #     location="Area 51, Nevada",
        #     contact_type=ContactType.PHYSICAL,
        #     signal_strength=8.5,
        #     duration_minutes=45,
        #     witness_count=5,
        #     message_received="Greetings from Zeta Reticuli"
        # )
        AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime.now(),
            location="Area 51, Nevada",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            message_received="Greetings from Zeta Reticuli"
        )
        # AlienContact(
        #     contact_id="AC_2024_001",
        #     timestamp=datetime.now(),
        #     location="Area 51, Nevada",
        #     contact_type=ContactType.RADIO,
        #     signal_strength=8.5,
        #     duration_minutes=45,
        #     witness_count=5
        # )
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
