from pydantic import BaseModel
from typing import List, Literal

class Vehicle(BaseModel):
    speed: float
    lane_deviation: float
    alcohol_score: float
    posture_score: float

class State(BaseModel):
    vehicles: List[Vehicle]
    traffic_density: float
    time_of_day: int
    risk_level: Literal["low", "medium", "high"]
    steps_left: int

class Action(BaseModel):
    signal: int
    alert_police: bool
    trigger_warning: bool

class StepResult(BaseModel):
    state: State
    reward: float
    done: bool
