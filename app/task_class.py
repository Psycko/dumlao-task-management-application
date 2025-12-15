"""Task Management Class Module

Provides the Task class which handles task operations including creating,
retrieving, updating, and deleting tasks through the database manager.
"""

from datetime import datetime, date
from app.db_class import DBManager

class Task:
    """Manages task operations and interactions with the database.
    
    This class serves as an intermediary between the CLI and the database,
    handling task creation, retrieval, updates, and deletion.
    
    Attributes:
        dbManager (DBManager): The database manager instance for MongoDB operations
        is_database_empty (bool): Boolean flag indicating if the database is empty
    """
    
    def __init__(self, dbManager: DBManager):
        """Initialize the Task manager.
        
        Args:
            dbManager (DBManager): Instance of DBManager for database operations
        """
        self.dbManager = dbManager

    def createID(self) -> str:
        """Generate a unique task ID based on the current date and task count.
        
        Task ID format: YYYYMMDD + sequence number (e.g., 202412150001)
        
        Returns:
            str: A unique task identifier
        """
        today = date.today()
        # Create ID with format YYYYMMDD + incremental counter for today's tasks
        taskID = f"{today.strftime('%Y%m%d')}{self.dbManager.checkTasksLen(today.strftime('%Y-%m-%d'))+1}"
        
        return taskID

    def getTimestamp(self) -> str:
        """Get the current timestamp.
        
        Returns:
            str: Current datetime as a formatted timestamp
        """
        now = datetime.now()
        timestamp = datetime.fromtimestamp(now.timestamp())

        return timestamp

    def saveNewTask(self,
        title: str,
        description: str,
        dueDate: str,
        prioLevel: str
    ) -> None:
        """Create and save a new task to the database.
        
        Args:
            title (str): Task title
            description (str): Task description
            dueDate (str): Due date in MM-DD-YYYY format
            prioLevel (str): Priority level (Low, Medium, High)
        """
        taskData: dict = {
            "taskID": self.createID(),
            "taskTitle": title,
            "taskDescription": description,
            "taskDueDate": dueDate,
            "taskPriorityLevel": prioLevel,
            "taskStatus": "Pending",
            "timestamp": self.getTimestamp()
        }
        self.dbManager.addTask(taskData)

    def getAllTasks(self) -> list:
        """Retrieve all tasks from the database."""
        return self.dbManager.getAllTasks()

    def getFilteredTasks(self, filter_type: str, filter_value: str) -> list:
        """Retrieve tasks based on filter criteria.
        
        Args:
            filter_type: 'dueDate', 'priority', or 'status'
            filter_value: the value to filter by
            
        Returns:
            List of filtered tasks
        """
        return self.dbManager.getTasksByFilter(filter_type, filter_value)

    def getTaskByID(self, taskID: str) -> dict:
        """Retrieve a specific task by taskID.
        
        Args:
            taskID: the unique task identifier
            
        Returns:
            Dictionary containing the task data
        """
        return self.dbManager.getTaskByID(taskID)

    def updateTask(self,
        taskID: str,
        title: str,
        description: str,
        dueDate: str,
        prioLevel: str
    ) -> bool:
        """Update task details.
        
        Args:
            taskID: the unique task identifier
            title: new task title
            description: new task description
            dueDate: new due date (MM-DD-YYYY format)
            prioLevel: new priority level
            
        Returns:
            True if update was successful, False otherwise
        """
        updateData = {
            "taskTitle": title,
            "taskDescription": description,
            "taskDueDate": dueDate,
            "taskPriorityLevel": prioLevel
        }
        return self.dbManager.updateTask(taskID, updateData)

    def updTaskComplete(self, taskID: str) -> bool:
        """Mark a task as completed.
        
        Args:
            taskID: the unique task identifier
            
        Returns:
            True if update was successful, False otherwise
        """
        return self.dbManager.updTaskComplete(taskID)

    def deleteTask(self, taskID: str) -> bool:
        """Delete a task from the database.
        
        Args:
            taskID: the unique task identifier
            
        Returns:
            True if deletion was successful, False otherwise
        """
        return self.dbManager.deleteTask(taskID)

    # def createID(self): (GET ALL TASK WITH THE SAME DATE THEN COUNT + 1)
    #     self.taskID = datetime.now().strftime("%m%d%Y") 
