# plates.py

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Plates must start with at least two letters
    if not s[0:2].isalpha():
        return False

    # Length between 2 and 6 characters
    if len(s) < 2 or len(s) > 6:
        return False

    # Numbers, if present, must be at the end
    number_started = False
    for i, char in enumerate(s):
        if char.isdigit():
            if not number_started:
                number_started = True
                # First number cannot be '0'
                if char == '0':
                    return False
            else:
                pass
        else:
            if number_started:
                # letter after number is not allowed
                return False

    # No periods, spaces, or punctuation
    if not s.isalnum():
        return False

    return True


if __name__ == "__main__":
    main()
