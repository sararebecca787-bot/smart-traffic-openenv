import random

def easy(env):
    for v in env.state_data.vehicles:
        v.alcohol_score = random.uniform(0.8, 1.0)

def medium(env):
    for v in env.state_data.vehicles:
        v.alcohol_score = random.uniform(0.4, 0.7)

def hard(env):
    for v in env.state_data.vehicles:
        v.alcohol_score = random.uniform(0.2, 0.5)
        v.lane_deviation = random.uniform(0.5, 0.8)
