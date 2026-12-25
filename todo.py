from tkinter import simpledialog
def show_menu(has_tasks):
    print("\n1. Add task")
    if has_tasks:
        print("2. List tasks")
        print("3. Edit a task")
        print("4. Quit")
    else:
        print("2. Quit")

def add_tasks(tasks):
    prompt_text = "Enter the task (empty Enter to finish): "
    while True:
        task = input(prompt_text).strip()
        if not task:
            break
        tasks.append(task)
        print("Task added.")
        prompt_text = "Add another task (empty Enter to finish): "

def list_tasks(tasks):
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

def edit_task(tasks):
    list_tasks(tasks)
    raw = input("Enter the task number to edit: ").strip()
    if not raw.isdigit():
        print("Please enter a valid task number.")
        return
    number = int(raw)
    if number < 1 or number > len(tasks):
        print("That task number does not exist.")
        return
    new_text = simpledialog.askstring(
        "Edit task",
        "Edit the task text:",
        initialvalue=tasks[number - 1],
    )
    if new_text is None:
        print("Edit cancelled.")
        return
    new_text = new_text.strip()
    if not new_text:
        print("Task text cannot be empty.")
        return
    tasks[number - 1] = new_text
    print("Task updated.")

def load_tasks():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as f:
            tasks = []
            for line in f:
                task = line.strip()
                if task:
                    tasks.append(task)
            return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.txt", "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")

def main():
    tasks = load_tasks()
    while True:
        has_tasks = len(tasks) > 0
        show_menu(has_tasks)
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_tasks(tasks)
            save_tasks(tasks)
        elif choice == "2":
            if has_tasks:
                list_tasks(tasks)
            else:
                print("Goodbye!")
                break
        elif choice == "3" and has_tasks:
            edit_task(tasks)
            save_tasks(tasks)
        elif choice == "4" and has_tasks:
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()