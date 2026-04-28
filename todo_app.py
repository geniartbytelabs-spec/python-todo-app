tasks = []

def show_menu():
    print("\nWelcome to the To-Do List App!")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")

def add_task():
    task = input("Enter a task: ").strip()

    if task == "":
        print("Task cannot be empty.")
    else:
        tasks.append(task)
        print("Task added successfully.")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks to show.")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def delete_task():
    if len(tasks) == 0:
        print("No tasks to delete.")
        return

    view_tasks()

    try:
        task_number = int(input("Enter the task number to delete: "))
        removed_task = tasks.pop(task_number - 1)
    except ValueError:
        print("Invalid input. Please enter a number.")
    except IndexError:
        print("Task does not exist. Please choose a valid task number.")
    else:
        print(f"Task '{removed_task}' deleted successfully.")
    finally:
        print("Returning to main menu...")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()