from dataclasses import dataclass
from typing import Optional

@dataclass
class Employee:
    id: Optional[int]
    name: str
    code: Optional[str] = None

@dataclass
class Fabric:
    id: Optional[int]
    name: str
    code: Optional[str] = None

@dataclass
class Machine:
    id: Optional[int]
    number: int
    model: Optional[str] = None

@dataclass
class Production:
    id: Optional[int]
    date: str
    machine_id: int
    employee_id: Optional[int]
    fabric_id: Optional[int]
    meters: float
