from dataclasses import dataclass


@dataclass(frozen=True)
class Report:
    id: int
    trail: str
    title: str
    state: str
    priority: int
