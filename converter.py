"""Unit conversion from plain sentences such as '5 km to mi'."""
import math

# How many of the group's base unit (metre, gram, second) one unit is worth.
UNITS = {
    "length": {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000,
               "in": 0.0254, "ft": 0.3048, "mi": 1609.344},
    "mass": {"mg": 0.001, "g": 1, "kg": 1000, "oz": 28.349523125, "lb": 453.59237},
    "time": {"s": 1, "min": 60, "h": 3600, "day": 86400},
}
TEMPERATURES = ("c", "f", "k")


def to_number(text):
    """Turn text into an int when possible, otherwise a float."""
    try:
        return int(text)
    except ValueError:
        value = float(text)
    if not math.isfinite(value):
        raise ValueError("the number must be finite")
    return value


def convert_temperature(value, source, target):
    celsius = {"c": value, "f": (value - 32) * 5 / 9, "k": value - 273.15}[source]
    if round(celsius, 9) < -273.15:
        raise ValueError("nothing is colder than absolute zero")
    return {"c": celsius, "f": celsius * 9 / 5 + 32, "k": celsius + 273.15}[target]


def group_of(unit):
    for group, units in UNITS.items():
        if unit in units:
            return group
    if unit in TEMPERATURES:
        return "temperature"
    raise ValueError(f"unknown unit {unit!r}")


def convert(value, source, target):
    group = group_of(source)
    if group != group_of(target):
        raise ValueError(f"cannot turn {group} into {group_of(target)}")
    if group == "temperature":
        return convert_temperature(value, source, target)
    return value * UNITS[group][source] / UNITS[group][target]


def parse(sentence):
    """Split '5 km to mi' into (5, 'km', 'mi')."""
    words = sentence.lower().split()
    if len(words) != 4 or words[2] not in ("to", "in"):
        raise ValueError("write it like this: 5 km to mi")
    try:
        value = to_number(words[0])
    except ValueError:
        raise ValueError(f"{words[0]!r} is not a usable number")
    return value, words[1], words[3]


def tidy(value, figures=6):
    """Round to a number of significant figures, using log10 to find the size."""
    if value == 0:
        return "0"
    places = figures - 1 - math.floor(math.log10(abs(value)))
    rounded = round(value, places)
    return f"{rounded:.{max(places, 0)}f}".rstrip("0").rstrip(".") if places > 0 \
        else str(int(rounded))
