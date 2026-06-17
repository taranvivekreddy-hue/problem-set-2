def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    return (
        has_valid_length(s)
        and starts_with_two_letters(s)
        and only_alphanumeric(s)
        and valid_number_rules(s)
    )


def has_valid_length(s):
    return 2 <= len(s) <= 6


def starts_with_two_letters(s):
    return s[0:2].isalpha()


def only_alphanumeric(s):
    return s.isalnum()


def valid_number_rules(s):
    # numbers (if any) must come only at the end
    found_number = False

    for i, c in enumerate(s):
        if c.isdigit():
            if not found_number:
                # first digit cannot be 0
                if c == "0":
                    return False
                found_number = True
        else:
            # if we already saw a number and then see a letter -> invalid
            if found_number:
                return False

    return True


main()