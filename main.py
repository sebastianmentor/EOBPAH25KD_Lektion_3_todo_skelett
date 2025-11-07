import todo as td

def list_todo_menu():
    while True:
        print("1. List all")
        print("2. List by done")
        print("3. List by priority")
        print("0. Go back")

        choice = input("Enter choice: ")

        if choice == "1":
            print(td.print_all_todos())

        elif choice == "2":
            todo_complete = input("List not completed todos? (y/n): ")
            if todo_complete not in "yYnN":
                print("Invalid answer!!")

            else:
                todo_complete = False if todo_complete in "yY" else True
                print(td.filter_by_done(todo_complete))

        elif choice == "3":
            priority = input("Enter priority: ")
            if priority.isdigit() and 1<= int(priority) <= 5:
                above = input(f"Do you want prioritys above {priority}? (y/n): ")
                if above not in "yYnN":
                    print("Not a valid answer!")
                    continue

                if above in "yY":
                    print(td.filter_by_priority(int(priority) -1, True))
                else:
                    print(td.filter_by_priority(int(priority),  False))

            else:
                print("Invalid priority!")
                    


        elif choice == "0":
            break

        else:
            print("Invalid choice!")

def main():
    td.seed_todos()

    print("Welcome to py-fun todos!")

    while True:
        print("1. Create todo")
        print("2. Mark as done")
        print("3. List todo")
        print("4. Delet toto")
        print("0. Quit")

        choice = input("Enter choice")

        if choice == "1":

            new_task = input("Enter new todo: ")
            new_task_priority = input("Enter priority: ")

            if not td.create_todo(new_task, new_task_priority):
                print("Todo already exist!")
            else:
                print("Todo added!")
            

        elif choice == "2":
            task_to_complete = input("Enter todo: ")
            if not td.mark_todo_done(task_to_complete):
                print(f"There exist no todo with todo {task_to_complete}")
            else:
                print("Todo added")

        elif choice == "3":
            list_todo_menu()

        elif choice == "4":
            task_to_delete = input("Enter todo to delete: ")
            if not td.remove_todo(task_to_delete):
                print("No todo to delete!")
            else:
                print("Todo deleted!")

        elif choice == "0":
            print("Thanks for today and good job! Se yoou later!")
            break

        else:
            print("Invalid choice! Try again!")


if __name__ == "__main__":
    main()