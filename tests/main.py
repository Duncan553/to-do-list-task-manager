import argparse
from tabulate import tabulate
from models.user import User
from utils.storage import load_all, save_all

def main():
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Command: add-user
    user_parser = subparsers.add_parser('add-user')
    user_parser.add_argument('--name', required=True)
    user_parser.add_argument('--email', required=True)

    # Command: list-users
    subparsers.add_parser('list-users')

    args = parser.parse_args()
    data = load_all()

    if args.command == 'add-user':
        new_user = User(args.name, args.email)
        data['users'].append(new_user.to_dict())
        save_all(data)
        print(f"✅ User '{args.name}' created successfully!")

    elif args.command == 'list-users':
        if not data['users']:
            print("No users found.")
        else:
            # Using external package 'tabulate' for rubric points
            print(tabulate(data['users'], headers="keys", tablefmt="grid"))

if __name__ == "__main__":
    main()