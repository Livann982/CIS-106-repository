

def save_to_file(donations, filename="clothing_donations.txt"):
    """Writes the current list of donated clothing items to an output text file."""
    with open(filename, "w") as file:
        file.write("Charity Clothing Donations\n")
        file.write("-" * 78 + "\n")
        file.write(
            f"{'Item':<16} {'Brand':<18} {'Size':<8} {'Condition':<16} {'Quality':<14}\n"
        )
        file.write("-" * 78 + "\n")
        for item in donations:
            file.write(
                f"{item['type']:<16} {item['brand']:<18} {item['size']:<8} "
                f"{item['condition']:<16} {item['quality']:<14}\n"
            )


def get_valid_choice(prompt, valid_options):
    """Helper function to ensure the user selects a valid option from a list."""
    while True:
        user_input = input(prompt).strip()
        for option in valid_options:
            if user_input.lower() == option.lower():
                return option
        print(f"Invalid entry. Please choose from: {', '.join(valid_options)}")


def add_clothing(donations):
    """Prompts the volunteer for clothing details and adds the donation to the list."""
    item_type = input("\nClothing Item (e.g., Jacket, Shirt, Jeans): ").strip()
    brand = input("Brand (or 'Unbranded'): ").strip()
    size = input("Size (e.g., XS, S, M, L, XL, 32x30): ").strip().upper()

    condition = get_valid_choice(
        "Condition (New with Tags / Gently Used / Worn): ",
        ["New with Tags", "Gently Used", "Worn"],
    )
    quality = get_valid_choice(
        "Quality Tier (Premium / Standard / Fair): ",
        ["Premium", "Standard", "Fair"],
    )

    clothing_record = {
        "type": item_type,
        "brand": brand,
        "size": size,
        "condition": condition,
        "quality": quality,
    }
    donations.append(clothing_record)
    save_to_file(donations)
    print(f"\n{brand} {item_type} (Size {size}) has been added to donations!")


def view_clothing(donations):
    """Displays all donated clothing items in a formatted table."""
    print("\nCharity Clothing Donations")
    print("-" * 78)
    print(
        f"{'Item':<16} {'Brand':<18} {'Size':<8} {'Condition':<16} {'Quality':<14}"
    )
    print("-" * 78)

    if not donations:
        print("No clothing donations currently recorded.")
    else:
        for item in donations:
            print(
                f"{item['type']:<16} {item['brand']:<18} {item['size']:<8} "
                f"{item['condition']:<16} {item['quality']:<14}"
            )


def find_clothing(donations):
    """Searches for donated clothing by item type or brand (case-insensitive)."""
    search_term = input("\nEnter clothing item or brand to search: ").strip()
    matches = []

    for item in donations:
        if (
            search_term.lower() in item["type"].lower()
            or search_term.lower() in item["brand"].lower()
        ):
            matches.append(item)

    if matches:
        print(f"\nFound {len(matches)} matching item(s) for '{search_term}':")
        for match in matches:
            print(
                f"- {match['brand']} {match['type']} | Size: {match['size']} | "
                f"Condition: {match['condition']} | Quality: {match['quality']}"
            )
    else:
        print(f"\nSorry, unable to find any donations matching '{search_term}'")


def delete_clothing(donations):
    """Removes a donated item from the list by item type and brand."""
    delete_type = input("\nEnter clothing item to remove: ").strip()
    delete_brand = input("Enter brand of item to remove: ").strip()

    for i, item in enumerate(donations):
        if (
            item["type"].lower() == delete_type.lower()
            and item["brand"].lower() == delete_brand.lower()
        ):
            removed = donations.pop(i)
            save_to_file(donations)
            print(
                f"\nRemoved {removed['brand']} {removed['type']} (Size {removed['size']}) from inventory."
            )
            return

    print(f"\nSorry, unable to find {delete_brand} {delete_type}")


def display_menu():
    """Displays the navigation menu and returns the user's choice."""
    print("\nCharity Clothing Drive")
    print("-" * 22)
    print("\t1. Add Clothing Donation")
    print("\t2. View Donations")
    print("\t3. Find Clothing")
    print("\t4. Delete Clothing")
    print("\t5. Quit")
    return input("\nSelect a choice: ").strip()


def main():
    """Main entry point that initializes data and runs the menu loop."""
    clothing_donations = []

    while True:
        choice = display_menu()

        if choice == "1":
            add_clothing(clothing_donations)
        elif choice == "2":
            view_clothing(clothing_donations)
        elif choice == "3":
            find_clothing(clothing_donations)
        elif choice == "4":
            delete_clothing(clothing_donations)
        elif choice == "5":
            save_to_file(clothing_donations)
            print("\nResults saved to clothing_donations.txt.")
            print("Goodbye")
            break
        else:
            print("\nInvalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()
