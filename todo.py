def show_menu(has_tasks):
    print("\n1. Add task")
    if has_tasks:
        print("2. List tasks")
        print("3. Quit")
    else:
        print("2. Quit")

def add_task(tasks):
    task = input("Enter the task: ").strip()
    if task:
        tasks.append(task)
        print("Task added.")
    else:
        print("Task cannot be empty.")

def list_tasks(tasks):
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

def main():
    tasks = []
    while True:
        has_tasks = len(tasks) > 0
        show_menu(has_tasks)
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            if has_tasks:
                list_tasks(tasks)
            else:
                print("Goodbye!")
                break
        elif choice == "3" and has_tasks:
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
    