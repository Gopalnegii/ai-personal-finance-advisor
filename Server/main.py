from services.extractor import extract_financial_data


def main():
    print("=== Personal Finance Extractor ===")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter query: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if not user_input:
            continue

        result = extract_financial_data(user_input)

        print("\nPARSED OUTPUT:")
        print(result)
        print("-" * 50)


if __name__ == "__main__":
    main()