import argparse
from tabulate import tabulate
from models.user import User
from utils.storage import load_all, save_all

def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command")

    user_parser = subparsers.add_parser('add-user')
    user_parser.add_argument('--name', required=True)
    user_parser.add_argument('--email', required=True)

    subparsers.add_parser('list-users')

    project_parser = subparsers.add_parser('add-project')
    project_parser.add_argument('--user', required=True)
    project_parser.add_argument('--title', required=True)

    task_parser = subparsers.add_parser('add-task')
    task_parser.add_argument('--project', required=True)
    task_parser.add_argument('--title', required=True)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    data = load_all()

    if 'users' not in data: 
        data['users'] = []
    if 'projects' not in data: 
        data['projects'] = []
    if 'tasks' not in data: 
        data['tasks'] = []

    if args.command == 'add-user':
        new_user = User(args.name, args.email)
        data['users'].append(new_user.to_dict())
        save_all(data)
        print(f"User '{args.name}' created successfully.")

    elif args.command == 'list-users':
        if not data['users']:
            print("No users found.")
        else:
            print(tabulate(data['users'], headers="keys", tablefmt="grid"))

    elif args.command == 'add-project':
        user_exists = any(u['name'] == args.user for u in data['users'])
        if not user_exists:
            print(f"Error: User '{args.user}' does not exist.")
        else:
            new_project = {"title": args.title, "user": args.user} 
            data['projects'].append(new_project)
            save_all(data)
            print(f"Project '{args.title}' assigned to {args.user}.")

    elif args.command == 'add-task':
        project_exists = any(p['title'] == args.project for p in data['projects'])
        if not project_exists:
            print(f"Error: Project '{args.project}' does not exist.")
        else:
            new_task = {"title": args.title, "project": args.project, "status": "Pending"}
            data['tasks'].append(new_task)
            save_all(data)
            print(f"Task '{args.title}' added to project '{args.project}'.")

if __name__ == "__main__":
    main()