"""Task Management Application - Main Entry Point

This module initializes the task management application by setting up
the database connection and launching the CLI interface.
"""

import sys
from app.cli import TaskCLI
from app.db_class import DBManager
from app.db_config import DB_URL, DATABASE_NAME, COLLECTION
from app.task_class import Task

def main():
    """Initialize and run the task management application.
    
    Establishes a connection to MongoDB, creates a Task manager instance,
    and launches the interactive CLI menu.
    """
    # Initialize database connection
    dbManager: DBManager = DBManager(DB_URL, DATABASE_NAME, COLLECTION)

    # Create task manager and CLI handler
    task: Task = Task(dbManager)
    cli: TaskCLI = TaskCLI(task)
    
    # Launch the main menu
    cli.menu()
    sys.exit()

if __name__ == "__main__":
    main()