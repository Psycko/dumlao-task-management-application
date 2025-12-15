# Dumlao Task Management Application

A command-line task management application built with Python and MongoDB. This application allows users to create, view, update, and delete tasks with features like priority levels, due dates, and task status tracking.

## Features

- **Add Tasks**: Create new tasks with title, description, due date, and priority level
- **View Tasks**: Display all tasks or filter by due date, priority level, or status
- **Update Tasks**: Modify task details or change task status (Pending/In Progress/Completed)
- **Delete Tasks**: Remove tasks from the database
- **Unique Task IDs**: Automatically generated task IDs based on date and sequence number
- **Status Tracking**: Tasks can be marked as Pending, In Progress, or Completed
- **Priority Levels**: Assign Low, Medium, or High priority to tasks
- **Data Persistence**: All tasks are stored in MongoDB for persistent storage

## Project Structure

```
dumlao-task-management-application/
├── README.md                 # Project documentation
├── requirements.txt          # Python package dependencies
└── app/
    ├── __init__.py          # Package initialization
    ├── main.py              # Application entry point
    ├── cli.py               # Command-line interface handler
    ├── task_class.py        # Task management class
    ├── db_class.py          # Database management class
    └── db_config.py         # Database configuration settings
```

## Prerequisites

Before running this application, ensure you have:

- **Python 3.7+** installed on your system
- **MongoDB** running locally (default: `localhost:27017`)
- **pip** (Python package manager)

### Installing MongoDB

- **Windows**: Download from https://www.mongodb.com/try/download/community
- **macOS**: `brew install mongodb-community`
- **Linux**: Follow distribution-specific instructions at https://docs.mongodb.com/manual/installation/

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/dumlao-task-management-application.git
   cd dumlao-task-management-application
   ```

2. **Create a virtual environment**:
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   After running the activation command, you should see `(.venv)` at the beginning of your terminal prompt, indicating the virtual environment is active.

   To deactivate the virtual environment when done, run:
   ```bash
   deactivate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   This installs:
   - `pymongo==4.15.5` - MongoDB Python driver
   - `dnspython==2.8.0` - DNS support for MongoDB

4. **Start MongoDB**:
   ```bash
   # Windows (if installed as service)
   net start MongoDB
   
   # macOS
   brew services start mongodb-community
   
   # Linux
   sudo systemctl start mongod
   ```

## Usage

1. **Run the application**:
   ```bash
   python -m app.main
   ```

2. **Main Menu Options**:
   ```
   Task Management Application
   ====================
   1. Add a task
   2. Display tasks
   3. Update a Task
   4. Delete a task
   5. Exit
   ```

### Adding a Task

1. Select option `1` from the main menu
2. Enter the task title
3. Enter the task description
4. Enter the due date (format: MM-DD-YYYY, must be today or later)
5. Enter priority level (Low, Medium, or High)

### Viewing Tasks

1. Select option `2` from the main menu
2. Choose from:
   - **Display all tasks**: View all tasks in the database
   - **Filter by Due Date**: View tasks due on a specific date (MM-DD-YYYY)
   - **Filter by Priority**: View tasks by priority level
   - **Filter by Status**: View tasks by status (Pending, In Progress, Completed)

### Updating Tasks

1. Select option `3` from the main menu
2. Choose to:
   - **Update Task Status**: Change a task's status to Pending or Completed
   - **Update Task Details**: Modify task title, description, due date, or priority
3. Enter the task ID (displayed when viewing tasks)

### Deleting Tasks

1. Select option `4` from the main menu
2. Enter the task ID to delete
3. Confirm deletion when prompted

### Exiting the Application

1. Select option `5` from the main menu
2. The application will display a goodbye message and exit

## Database Schema

### Task Document

Each task in MongoDB is stored with the following structure:

```json
{
  "taskID": "202412150001",
  "taskTitle": "Complete project documentation",
  "taskDescription": "Write comprehensive documentation for the task management app",
  "taskDueDate": "12-31-2024",
  "taskPriorityLevel": "High",
  "taskStatus": "Pending",
  "timestamp": "2024-12-15 14:30:45.123456"
}
```

**Field Descriptions**:
- `taskID` (string): Unique identifier (YYYYMMDD + sequence number)
- `taskTitle` (string): The title of the task
- `taskDescription` (string): Detailed description of the task
- `taskDueDate` (string): Due date in MM-DD-YYYY format
- `taskPriorityLevel` (string): Priority level (Low, Medium, High)
- `taskStatus` (string): Current status (Pending, In Progress, Completed)
- `timestamp` (datetime): When the task was created

## Configuration

### Database Settings

Edit `app/db_config.py` to change database connection settings:

```python
DB_URL = "mongodb://localhost:27017/"    # MongoDB connection URI
DATABASE_NAME = "task_db"                 # Database name
COLLECTION = "tasks"                      # Collection name
```

For remote MongoDB instances, update `DB_URL` with your connection string.

## Module Documentation

### `main.py`
Entry point for the application. Initializes the database connection, creates task and CLI managers, and launches the interactive menu.

### `cli.py`
Handles all user interface interactions through a command-line menu system. Includes:
- Input validation for strings, dates, and priority levels
- Menu navigation and user prompts
- Task display formatting

### `task_class.py`
Manages task operations and acts as an intermediary between the CLI and database. Provides methods for:
- Creating unique task IDs
- Generating timestamps
- Saving, retrieving, updating, and deleting tasks

### `db_class.py`
Manages all MongoDB operations including:
- Database connection
- CRUD operations (Create, Read, Update, Delete)
- Task filtering by various criteria
- Error handling

### `db_config.py`
Stores database configuration constants for MongoDB connection and database/collection names.

## Error Handling

The application includes error handling for:
- Invalid input formats (dates, priorities, empty strings)
- Database connection failures
- Missing or invalid task IDs
- MongoDB operation errors

All errors are logged to the console with descriptive messages.

## Validation Rules

- **Task Title & Description**: Cannot be empty
- **Due Date**: Must be in MM-DD-YYYY format and not in the past
- **Priority Level**: Must be Low, Medium, or High
- **Task Status**: Must be Pending, In Progress, or Completed
- **Task ID**: Automatically generated, format: YYYYMMDD + sequence number

## Troubleshooting

### MongoDB Connection Error
If you see "Database did not connect successfully":
1. Ensure MongoDB is running
2. Check that MongoDB is accessible at `localhost:27017`
3. Verify your firewall settings
4. Update `DB_URL` in `db_config.py` if using a different host/port

### Invalid Date Format
- Ensure you use MM-DD-YYYY format (e.g., 12-25-2024)
- The due date must be today or in the future

### Module Import Errors
1. Ensure you're running the application from the project root directory
2. Verify all required packages are installed: `pip install -r requirements.txt`
3. Check that Python 3.7+ is being used

## Future Enhancements

- User authentication and multi-user support
- Task categories and tags
- Recurring tasks
- Task reminders and notifications
- REST API interface
- Web-based UI
- Task dependencies and subtasks
- Export tasks to CSV/PDF
- Task search functionality

## License

This project is open source and available under the MIT License.

## Author

CJ Dumlao

## Support

For issues, questions, or contributions, please create an issue on the GitHub repository.

