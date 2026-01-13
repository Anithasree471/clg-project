# behavior_simulator.py

import random

def simulate_behavior():
    """
    Simulated USB behavior features
    """
    file_access_count = random.randint(1, 120)
    access_duration = random.randint(1, 60)  # minutes
    access_time = random.choice([0, 1])  # 1 = office hours, 0 = odd hours

    return [file_access_count, access_duration, access_time]
