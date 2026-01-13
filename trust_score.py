# trust_score.py

class TrustScore:
    def __init__(self):
        self.score = 50  # Neutral start (cold-start solved)

    def update(self, ml_prediction):
        """
        ml_prediction:
        1 = Normal behavior
        0 = Suspicious behavior
        """
        if ml_prediction == 1:
            self.score = min(100, self.score + 5)
        else:
            self.score = max(0, self.score - 10)

    def status(self):
        if self.score >= 80:
            return "Trusted"
        elif self.score >= 50:
            return "Monitor"
        else:
            return "Blocked"
