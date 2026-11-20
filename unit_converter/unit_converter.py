import math

UNITS = {
    "length": {
        "meter": (1.0, 0.0),
        "kilometer": (1000.0, 0.0),
        "mile": (1609.34, 0.0),
        "foot": (0.3048, 0.0),
        "inch": (0.0254, 0.0),
        "yard": (0.9144, 0.0),
    },
    "temperature": {
        "celsius": (1.0, 0.0),
        "fahrenheit": (5.0 / 9.0, -32.0),
        "kelvin": (1.0, -273.15),
        "rankine": (5.0 / 9.0, -491.67),
    },
}

ALIASES = {
    "length": {
        "m": "meter",
        "km": "kilometer",
        "mi": "mile",
        "ft": "foot",
        "in": "inch",
        "yd": "yard",
    },
    "temperature": {
        "c": "celsius",
        "f": "fahrenheit",
        "k": "kelvin",
        "r": "rankine",
    },
}


def resolve_unit(unit, category):
    """Turn an alias (like 'km') into its full name ('kilometer')."""
    category_aliases = ALIASES.get(category, {})
    return category_aliases.get(unit, unit)


def convert(value, from_unit, to_unit, category):
    if category not in UNITS:
        raise ValueError(f"Invalid category: {category}")

    # Resolve aliases before validating
    from_unit = resolve_unit(from_unit, category)
    to_unit = resolve_unit(to_unit, category)

    if from_unit not in UNITS[category]:
        raise ValueError(f"Invalid from_unit: {from_unit}")

    if to_unit not in UNITS[category]:
        raise ValueError(f"Invalid to_unit: {to_unit}")

    from_factor, from_offset = UNITS[category][from_unit]
    to_factor, to_offset = UNITS[category][to_unit]

    base_value = (value + from_offset) * from_factor
    converted_value = (base_value / to_factor) - to_offset

    return converted_value


def run_tests():
    assert round(convert(1, "m", "km", "length"), 4) == 0.001
    assert round(convert(1, "kilometer", "m", "length"), 4) == 1000.0
    assert round(convert(212, "f", "c", "temperature"), 4) == 100.0
    assert round(convert(0, "c", "k", "temperature"), 4) == 273.15
    assert round(convert(491.67, "r", "c", "temperature"), 4) == 0.0
    print("All tests passed!")


def main():
    while True:
        print("\nCategories:", ", ".join(UNITS.keys()))
        category = input("Choose a category (or 'q' to quit): ").strip().lower()
        if category == "q":
            break
        if category not in UNITS:
            print("Invalid category. Try again, the valid categories are:", ", ".join(UNITS.keys()))
            continue

        print("Available units:", ", ".join(UNITS[category].keys()))
        from_unit = resolve_unit(input("Convert from: ").strip().lower(), category)
        if from_unit not in UNITS[category]:
            print(f"Invalid unit: {from_unit}")
            continue

        to_unit = resolve_unit(input("Convert to: ").strip().lower(), category)
        if to_unit not in UNITS[category]:
            print(f"Invalid unit: {to_unit}")
            continue

        while True:
            try:
                value = float(input(f"Enter value in {from_unit}: "))
                
            except ValueError:
                print("Please enter a valid number.")
            else:
                if math.isfinite(value):
                    result = convert(value, from_unit, to_unit, category)
                    print(f"\nResult: {value} {from_unit} = {result:.4f} {to_unit}")
                    break
                else:
                    print("Please enter a finite number.")
                


if __name__ == "__main__":
    # run_tests()
    main()