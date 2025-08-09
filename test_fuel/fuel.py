# fuel.py

def main():
    while True:
        fraction = input("Fraction: ")
        try:
            percentage = convert(fraction)
        except (ValueError, ZeroDivisionError):
            continue
        else:
            print(gauge(percentage))
            break


def convert(fraction):
    """Convert X/Y fraction to integer percentage."""
    num, denom = fraction.split("/")
    num = int(num)
    denom = int(denom)
    if denom == 0:
        raise ZeroDivisionError
    if num > denom:
        raise ValueError
    return round((num / denom) * 100)


def gauge(percentage):
    """Return fuel level as string based on percentage."""
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
