def main():
    print("Hi there! Welcome to your personal to-do list")
    tasks = [] 

    while True:
        print("\nHey! What would you like to do with your tasks today?")
        print("1. Add some new tasks")
        print("2. See what tasks you have so far")
        print("3. Mark a task as completed")
        print("4. I'm done, exit the app")
        choice = input("Enter your choice here (1-4): ").strip()

        if choice == '1':
            try:
                count = int(input("How many tasks do you wanna add? "))
            except ValueError:
                print("Oops! Please enter a number.")
                continue
            
            for i in range(count):
                task_desc = input(f"Task {i+1} description: ").strip()
                tasks.append({"desc": task_desc, "done": False})
            print(f"Added {count} task(s). Good job!")

        elif choice == '2':
            if not tasks:
                print("No tasks yet. Let's add some!")
            else:
                print("\nHere are your tasks:")
                for idx, task in enumerate(tasks, 1):
                    status = "✓ Done" if task["done"] else "⨯ To Do"
                    print(f"{idx}. {task['desc']} [{status}]")

        elif choice == '3':
            if not tasks:
                print("Nothing to mark done yet. Add some tasks first.")
                continue
            
            try:
                task_num = int(input("Which task number did you finish? "))
                if 1 <= task_num <= len(tasks):
                    tasks[task_num - 1]["done"] = True
                    print(f"Nice! Task {task_num} marked as done.")
                else:
                    print("Hmm, that number doesn't match any task.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '4':
            confirm = input("Are you sure you want to quit? (yes/no): ").strip().lower()
            if confirm == 'yes':
                print("Goodbye! Stay productive!")
                break
            else:
                print("Alright, let's keep going!")

        else:
            print("Invalid input. Please try again with 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
