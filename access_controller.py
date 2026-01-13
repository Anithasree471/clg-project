# access_controller.py

import time

class AccessController:
    def __init__(self, base_time=10):
        self.base_time = base_time  # seconds (simulation)

    def grant_access(self, trust_score):
        if trust_score >= 80:
            return self.base_time * 3
        elif trust_score >= 50:
            return self.base_time
        else:
            return 0

    def start_access(self, duration):
        if duration == 0:
            print("Access Denied (Time = 0)")
            return False

        print(f"USB Access Granted for {duration} seconds")
        time.sleep(duration)
        print("Access Time Expired")
        return True
