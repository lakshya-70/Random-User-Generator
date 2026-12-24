#88th github project --> Random User Generator
print('----------Random User Generator----------')
import requests


def get_users(count):
    url = f"https://randomuser.me/api/?results={count}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json().get("results", [])


def show_user(index, user):
    name = user["name"]
    full_name = f"{name['first']} {name['last']}"
    gender = user["gender"].title()
    age = user["dob"]["age"]
    email = user["email"]
    phone = user["phone"]
    city = user["location"]["city"]
    country = user["location"]["country"]
    username = user["login"]["username"]

    print(f"\n{index}. {full_name} ({gender}, {age})")
    print(f"   Username: {username}")
    print(f"   Email:    {email}")
    print(f"   Phone:    {phone}")
    print(f"   Location: {city}, {country}")


def main():
    print("RANDOM USER GENERATOR")

    raw = input("How many users to generate (1-20, default 1): ").strip()
    count = int(raw) if raw.isdigit() and 1 <= int(raw) <= 20 else 1

    try:
        users = get_users(count)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return

    if not users:
        print("No users found.")
        return

    for i, user in enumerate(users, 1):
        show_user(i, user)

main()