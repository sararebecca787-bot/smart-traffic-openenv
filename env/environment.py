import random
from .models import State, Action, StepResult, Vehicle

class TrafficEnv:

    def __init__(self):
        self.state_data = None

    def _compute_risk(self, vehicles):
        avg = sum([v.alcohol_score + v.lane_deviation for v in vehicles]) / len(vehicles)
        if avg > 1.2:
            return "high"
        elif avg > 0.7:
            return "medium"
        return "low"

    def reset(self):
        vehicles = [
            Vehicle(
                speed=random.uniform(20, 80),
                lane_deviation=random.uniform(0, 1),
                alcohol_score=random.uniform(0, 1),
                posture_score=random.uniform(0, 1),
            )
            for _ in range(random.randint(2, 5))
        ]

        self.state_data = State(
            vehicles=vehicles,
            traffic_density=random.uniform(0, 1),
            time_of_day=random.choice([0, 1]),
            risk_level="low",
            steps_left=8
        )

        self.state_data.risk_level = self._compute_risk(vehicles)
        return self.state_data

    def step(self, action: Action):
        s = self.state_data
        reward = 0.0

        high_risk = any(v.alcohol_score > 0.7 for v in s.vehicles)

        if high_risk and action.alert_police:
            reward += 0.4

        if any(v.lane_deviation > 0.6 for v in s.vehicles) and action.trigger_warning:
            reward += 0.2

        if s.traffic_density > 0.7 and action.signal == 1:
            reward += 0.2

        if high_risk and action.signal == 1:
            reward -= 0.5

        for v in s.vehicles:
            risk = (v.alcohol_score + v.lane_deviation) / 2
            if risk > 0.7 and random.random() < 0.2:
                reward -= 0.7

        reward -= 0.01

        for v in s.vehicles:
            v.speed += random.uniform(-5, 5)
            v.lane_deviation = min(1, max(0, v.lane_deviation + random.uniform(-0.1, 0.1)))

        s.steps_left -= 1
        s.risk_level = self._compute_risk(s.vehicles)

        done = s.steps_left <= 0
        reward = max(0.0, min(1.0, reward))

        self.state_data = s
        return StepResult(state=s, reward=reward, done=done)

    def state(self):
        return self.state_data
