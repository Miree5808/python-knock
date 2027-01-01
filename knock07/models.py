from dataclasses import dataclass
from typing import Literal

Plan = Literal["free", "paid"]


@dataclass
class Member:
    id: int
    name: str
    plan: Plan
    email: str | None = None
