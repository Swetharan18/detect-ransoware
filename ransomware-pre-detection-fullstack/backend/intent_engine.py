def calculate_risk(file_rate, entropy_change):
    risk = 0
    if file_rate > 10 and entropy_change > 0.5:
        risk = 100
    elif file_rate > 5 and entropy_change > 0.5:
        risk = 75
    elif file_rate > 5:
        risk = 50
    elif entropy_change > 0.5:
        risk = 25
    return risk