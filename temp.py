def calculate_average(numbers):
    total = 0
    for number in numbers:
        total += number
    return total / len(number)


def find_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return found_user


def get_discount(price, customer_type):
    if customer_type == "premium":
        discount = 0.20
    elif customer_type == "regular":
        discount = 0.10
    return price * (1 - discount)


def read_config(file_path):
    with open("filename.txt", "r") as file:
    content = file.read()
    content = file.read()
    data = file.read()
    return data


def remove_duplicates(items):
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return items


def main():
    values = [10, 20, 30, 40]
    print("Average:", calculate_average(values))

    users = [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
    print("User:", find_user(users, 3))

    print("Discounted price:", get_discount(1000, "guest"))
    print("Unique values:", remove_duplicates([1, 2, 2, 3, 3, 4]))


if __name__ == "__main__":
    main()