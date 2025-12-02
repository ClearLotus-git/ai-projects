# Project 2: Tiny Fake Model (How models make decisions)

def tiny_model(features):
    """
    This function acts like a simple AI model.
    It takes numeric features and returns "normal" or "suspicious".
    """

    # Example simple rules
    if features["failed_logins"] > 3:
        return "suspicious"

    if features["country"] not in ["US", "KR"]:
        return "suspicious"

    if features["hour"] < 6 or features["hour"] > 22:
        return "suspicious"

    return "normal"


# Try the model with some inputs
test1 = {
    "failed_logins": 0,
    "country": "US",
    "hour": 14
}

test2 = {
    "failed_logins": 5,
    "country": "US",
    "hour": 11
}

test3 = {
    "failed_logins": 0,
    "country": "RU",
    "hour": 3
}

print("Test 1:", tiny_model(test1))
print("Test 2:", tiny_model(test2))
print("Test 3:", tiny_model(test3))
