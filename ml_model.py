# ml_model.py

def predict_behavior(features):
    """
    Simple ML-like decision logic
    features = [file_access_count, access_duration, access_time]
    """

    file_count, duration, access_time = features

    # Rule-based ML simulation
    if file_count < 40 and duration < 20 and access_time == 1:
        return 1   # Normal
    else:
        return 0   # Suspicious
