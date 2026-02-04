def respond(risk):
    if risk >= 50:
        with open("LOCKDOWN.flag", "w") as f:
            f.write("Lockdown triggered due to high risk.")
        return True
    return False