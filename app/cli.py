"""Command Line Interface Module for Task Management

Provides the TaskCLI class that handles all user interactions through
a text-based menu system.
"""

import sys
import os
from datetime import datetime, date
from app.task_class import Task

class TaskCLI:
    """Command-line interface for the task management system.
    
    Provides an interactive menu for users to add, view, update, and delete tasks.
    
    Attributes:
        task_manager (Task): The task manager instance
        running (bool): Flag to control the application loop
        select (int): Stores the user's menu selection
    """
    
    def __init__(self, taskManager: Task) -> None:
        """Initialize the CLI interface.
        
        Args:
            task_manager (Task): The task manager instance to use for operations
        """
        self.taskManager: Task = taskManager
        self.running = True
        self.select: int

    def string_validation(self, string: str) -> bool:
        """Validate that a string is not empty.
        
        Args:
            string (str): The string to validate
            
        Returns:
            bool: True if string is not empty, False otherwise
        """
        try:
            return string != ""

        except ValueError:
            return False

    def date_validation(self, dueDate: str) -> bool:
        """Validate that a date is in correct format and not in the past.
        
        Args:
            dueDate (str): Date string in MM-DD-YYYY format
            
        Returns:
            bool: True if date is valid and not in past, False otherwise
        """
        try:
            today = date.today()
            parsed_date = datetime.strptime(dueDate, "%m-%d-%Y").date()
            return parsed_date >= today
        except ValueError:
            return False

    def setTaskTitle(self) -> str:
        """Prompt user to enter a task title.
        
        Returns:
            str: The task title entered by the user
        """
        taskTitle = input("Enter task title: ")
        if self.string_validation(taskTitle):
            return taskTitle
        else:
            print("Item name cannot be empty.")
            return self.setTaskTitle()

    def setTaskDesc(self) -> str:
        """Prompt user to enter a task description.
        
        Returns:
            str: The task description entered by the user
        """
        taskDesc = input("Enter task description: ")
        if self.string_validation(taskDesc):
            return taskDesc
        else:
            print("Item name cannot be empty.")
            return self.setTaskDesc()

    def setDueDate(self) -> str:
        """Prompt user to enter a task due date.
        
        Returns:
            str: The due date in MM-DD-YYYY format
        """
        month = input("Enter month: ")
        day = input("Enter day: ")
        year = input("Enter year: ")
        date = "-".join([month, day, year])
        if self.date_validation(date):
            return date
        else:
            print("Invalid due date.")
            return self.setDueDate()

    def setPrioLevel(self) -> str:
        """Prompt user to enter a task priority level.
        
        Returns:
            str: The priority level (Low, Medium, or High)
        """
        prioLevel = input("Enter Priority Level (Low, Medium, High): ").title()
        if prioLevel in ("Low", "Medium", "High"):
            return prioLevel
        else:
            print("Invalid priority level.")
            return self.setPrioLevel()

    def addTask(self) -> None:
        """Handle the add task workflow.
        
        Prompts user for task details and saves the new task to the database.
        """
        title = self.setTaskTitle()
        description = self.setTaskDesc()
        dueDate = self.setDueDate()
        prioLevel = self.setPrioLevel()

        self.taskManager.saveNewTask(title, description, dueDate, prioLevel)
        input("Item successfully added. Press any key to continue...")
        return

    def _print_tasks(self, tasks: list) -> None:
        """Format and display tasks in a readable table format.
        
        Args:
            tasks (list): List of task dictionaries to display
        """
        os.system('cls')
        print("\n" + "-" * 80)
        for task in tasks:
            print(f"ID: {task.get('taskID')}")
            print(f"Title: {task.get('taskTitle')}")
            print(f"Description: {task.get('taskDescription')}")
            print(f"Due Date: {task.get('taskDueDate')}")
            print(f"Priority: {task.get('taskPriorityLevel')}")
            print(f"Status: {task.get('taskStatus')}")
            print("-" * 80)
        input("Press space to exit...")
        print()

    def displayTasks(self) -> None:
        """Display task viewing menu with filter options.
        
        Allows user to view all tasks or filter by due date, priority, or status.
        """
        os.system('cls')
        print("1. Display all task")
        print("2. Filter by Due Date")
        print("3. Filter by Priority")
        print("4. Filter by Status")
        print("5. Return")

        choice = input("Enter action: ")

        if choice == "1":
            # Display all tasks
            tasks = self.taskManager.getAllTasks()
            if not tasks:
                print("No tasks found.")
            else:
                self._print_tasks(tasks)

        elif choice == "2":
            # Filter by due date
            due_date = input("Enter due date (MM-DD-YYYY): ")
            if self.date_validation(due_date):
                tasks = self.taskManager.getFilteredTasks("dueDate", due_date)
                if not tasks:
                    print(f"No tasks found for due date {due_date}.")
                else:
                    print(f"\nTasks due on {due_date}:")
                    self._print_tasks(tasks)
            else:
                print("Invalid date format. Please use MM-DD-YYYY.")

        elif choice == "3":
            # Filter by priority
            priority = input("Enter priority (Low, Medium, High): ").title()
            if priority in ("Low", "Medium", "High"):
                tasks = self.taskManager.getFilteredTasks("priority", priority)
                if not tasks:
                    print(f"No tasks found with priority {priority}.")
                else:
                    print(f"\nTasks with {priority} priority:")
                    self._print_tasks(tasks)
            else:
                print("Invalid priority. Please enter Low, Medium, or High.")

        elif choice == "4":
            # Filter by status
            status = input("Enter status (Pending, In Progress, Completed): ").title()
            if status in ("Pending", "In Progress", "Completed"):
                tasks = self.taskManager.getFilteredTasks("status", status)
                if not tasks:
                    print(f"No tasks found with status {status}.")
                else:
                    print(f"\nTasks with status {status}:")
                    self._print_tasks(tasks)
            else:
                print("Invalid status. Please enter Pending, In Progress, or Completed.")

        elif choice == "5":
            self.menu()

        else:
            print("Invalid selection.")
            self.displayTasks()

    def updateTask(self) -> None:
        """Handle task updates with options for status or details."""
        os.system('cls')
        print("=" * 20)
        print("Update Task")
        print("=" * 20)
        print("1. Update Task Status")
        print("2. Update Task Details")
        print("3. Display All Tasks")
        print("4. Return")
        print("=" * 20)

        choice = input("Enter action: ")

        if choice == "1":
            # Update Task Status
            taskID = input("Enter Task ID: ")
            task = self.taskManager.getTaskByID(taskID)
            
            if task:
                current_status = task.get('taskStatus')
                print(f"\nCurrent Status: {current_status}")
                status_choice = input("Mark as (1. Pending / 2. In Progress / 3. Completed): ")
                
                status_map = {
                    "1": "Pending",
                    "2": "In Progress",
                    "3": "Completed"
                }
                
                if status_choice in status_map:
                    new_status = status_map[status_choice]
                    
                    # Check if the status is already the current status
                    if new_status == current_status:
                        print(f"Task status is already '{new_status}'.")
                    else:
                        update_data = {"taskStatus": new_status}
                        if self.taskManager.dbManager.updateTask(taskID, update_data):
                            print(f"Task status updated to {new_status}.")
                        else:
                            print("Failed to update task status.")
                else:
                    print("Invalid selection.")
            else:
                print(f"Task with ID {taskID} not found.")

        elif choice == "2":
            # Update Task Details
            taskID = input("Enter Task ID: ")
            task = self.taskManager.getTaskByID(taskID)
            
            if task:
                print(f"\nUpdating task: {task.get('taskTitle')}")
                title = self.setTaskTitle()
                description = self.setTaskDesc()
                dueDate = self.setDueDate()
                prioLevel = self.setPrioLevel()
                
                if self.taskManager.updateTask(taskID, title, description, dueDate, prioLevel):
                    print("Task details updated successfully.")
                else:
                    print("Failed to update task details.")
            else:
                print(f"Task with ID {taskID} not found.")

        elif choice == "3":
            # Display All Tasks
            tasks = self.taskManager.getAllTasks()
            if not tasks:
                print("No tasks found.")
            else:
                self._print_tasks(tasks)
                self.updateTask()

        elif choice == "4":
            self.menu()

        else:
            print("Invalid selection.")
            self.updateTask()

    def deleteTask(self) -> None:
        """Handle task deletion with options."""
        os.system('cls')
        print("=" * 20)
        print("Delete Task")
        print("=" * 20)
        print("1. Delete a Task")
        print("2. Display All Tasks")
        print("3. Return")
        print("=" * 20)

        choice = input("Enter action: ")

        if choice == "1":
            # Delete a Task
            taskID = input("Enter Task ID to delete: ")
            task = self.taskManager.getTaskByID(taskID)
            
            if task:
                print(f"\nTask to delete: {task.get('taskTitle')}")
                confirm = input("Are you sure you want to delete this task? (yes/no): ").lower()
                
                if confirm == "yes":
                    if self.taskManager.deleteTask(taskID):
                        print("Task deleted successfully.")
                    else:
                        print("Failed to delete task.")
                else:
                    print("Deletion cancelled.")
            else:
                print(f"Task with ID {taskID} not found.")

        elif choice == "2":
            # Display All Tasks
            tasks = self.taskManager.getAllTasks()
            if not tasks:
                print("No tasks found.")
            else:
                self._print_tasks(tasks)
                self.deleteTask()

        elif choice == "3":
            self.menu()

        else:
            print("Invalid selection.")
            self.deleteTask()

    def menu(self) -> None:
        """Display the main menu and handle user input.
        
        Provides the main application loop and menu navigation.
        """
        while self.running:
            os.system('cls')
            print("=" * 20 + "\n")
            print("Task Management Application")
            print("\n" + "=" * 20)
            print("1. Add a task")
            print("2. Display tasks")
            print("3. Update a Task")
            print("4. Delete a task")
            print("5. Exit")
            print("\n" + "=" * 20)

            try:
                self.select = int(input("Enter action: "))
                if self.select != 0:
                    match self.select:
                        case 1:
                            os.system('cls')
                            self.addTask()
                        case 2:
                            os.system('cls')
                            self.displayTasks()
                        case 3:
                            os.system('cls')
                            self.updateTask()
                        case 4:
                            os.system('cls')
                            self.deleteTask()
                        case 5:
                            os.system('cls')
                            print("Thank you for using this application!")
                            # time.sleep(1)
                            self.running = False
                            return
                        case _:
                            print("Choices only range from 1 - 5.")
                else:
                    print("Selection cannot be empty.")
            except Exception as e:
                print(e)