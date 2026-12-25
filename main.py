import converter


def main():
    print("Convert with a sentence such as 5 km to mi. Type units or q.")
    while True:
        text = input("\n> ").strip()
        if text.lower() == "q":
            break
        if text.lower() == "units":
            for group, units in converter.UNITS.items():
                print(f"{group:<12}: {', '.join(units)}")
            print(f"{'temperature':<12}: {', '.join(converter.TEMPERATURES)}")
            continue
        try:
            value, source, target = converter.parse(text)
            result = converter.convert(value, source, target)
        except ValueError as error:
            print(f"Sorry, {error}.")
        else:
            print(f"{value} {source} = {converter.tidy(result)} {target}")
            print(f"({type(value).__name__} in, {type(result).__name__} out)")


if __name__ == "__main__":
    main()
