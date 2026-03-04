
def analyze_value(value):
    value_type = type(value).__name__
    truthy = bool(value)

    try:
        length = len(value)
    except TypeError:
        length = "N/A"

    return f"Value: {value} | Type: {value_type} | Truthy: {truthy} | Length: {length}"


if __name__ == "__main__":
    print(analyze_value(42))
    print(analyze_value(""))
    print(analyze_value([1,2,3]))
