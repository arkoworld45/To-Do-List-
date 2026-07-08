# ==========================
# Simple To-Do App (Python)
# ==========================

# Empty list to store tasks
tasks = []

# Keep the program running
while True:

    # Display menu
    print("\n========== TO-DO APP ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    # Get user's choice
    choice = input("Enter your choice (1-4): ")

    # ------------------------
    # Add Task
    # ------------------------
    if choice == "1":
        task = input("Enter a new task: ")

        if task.strip() == "":
            print("Task cannot be empty!")
        else:
            tasks.append(task)
            print("✅ Task added successfully!")

    # ------------------------
    # View Tasks
    # ------------------------
    elif choice == "2":

        if len(tasks) == 0:
            print("\n📋 No tasks found.")

        else:
            print("\n📋 Your Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    # ------------------------
    # Delete Task
    # ------------------------
    elif choice == "3":

        if len(tasks) == 0:
            print("No tasks to delete.")

        else:
            print("\nYour Tasks:")

            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

            try:
                number = int(input("Enter task number to delete: "))

                if 1 <= number <= len(tasks):
                    removed_task = tasks.pop(number - 1)
                    print(f"🗑️ '{removed_task}' deleted successfully.")
                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

    # ------------------------
    # Exit
    # ------------------------
    elif choice == "4":
        print("👋 Thanks for using the To-Do App!")
        break

    # ------------------------
    # Invalid Choice
    # ------------------------
    else:
        print("❌ Invalid choice. Please try again.")
