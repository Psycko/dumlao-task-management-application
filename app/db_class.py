"""Database Management Module

Provides the DBManager class for handling all MongoDB operations including
connection management, CRUD operations, and data filtering.
"""

from pymongo import MongoClient

class DBManager:
    """Manages MongoDB database operations for the task management system.
    
    This class handles all interactions with MongoDB including connecting,
    adding, retrieving, updating, and deleting tasks.
    
    Attributes:
        client (MongoClient): MongoDB client instance
        db: MongoDB database instance
        collection: MongoDB collection for storing tasks
    """
    
    def __init__(self, 
        connection_string: str, 
        db_name: str, 
        collection_name: str
    ) -> None:
        """Initialize the database connection.
        
        Args:
            connection_string (str): MongoDB connection URI
            db_name (str): Name of the database
            collection_name (str): Name of the collection
        """
        try:
            self.client = MongoClient(connection_string)
            self.db = self.client[db_name]
            self.collection = self.db[collection_name]

            print("Database successfully connected.")
            
        except Exception as e:
            print("Database did not connect successfully.")
            return

    def checkTasksLen(self, date: str) -> int:
        """Count tasks with a specific due date.
        
        Args:
            date (str): Due date to check (MM-DD-YYYY format)
            
        Returns:
            int: Number of tasks with the specified due date
        """
        try:
            count = self.collection.count_documents({"taskDueDate": date})
            return count
        except Exception as e:
            print(f"Error checking tasks: {e}")
            return 0

    def addTask(self, taskData) -> None:
        """Add one or more tasks to the database.
        
        Args:
            taskData: Either a dictionary (single task) or list of dictionaries (multiple tasks)
        """
        try:
            # Handle single dict by wrapping in list
            if isinstance(taskData, dict):
                taskData = [taskData]
            
            if isinstance(taskData, list) and len(taskData) > 0:
                result = self.collection.insert_many(taskData)
                return result.inserted_ids
            else:
                print("taskData must be a non-empty list or dictionary")
        except Exception as e:
            print(f"Error inserting tasks: {e}")

    def getAllTasks(self) -> list:
        """Retrieve all tasks from the database."""
        try:
            tasks = list(self.collection.find())
            return tasks
        except Exception as e:
            print(f"Error retrieving all tasks: {e}")
            return []

    def getTasksByFilter(self, filter_type: str, filter_value: str) -> list:
        """Retrieve tasks based on filter type and value.
        
        Args:
            filter_type: 'dueDate', 'priority', or 'status'
            filter_value: the value to filter by
            
        Returns:
            List of matching tasks
        """
        try:
            query = {}
            if filter_type.lower() == 'duedate':
                query = {"taskDueDate": filter_value}
            elif filter_type.lower() == 'priority':
                query = {"taskPriorityLevel": filter_value.title()}
            elif filter_type.lower() == 'status':
                query = {"taskStatus": filter_value.title()}
            else:
                print("Invalid filter type.")
                return []

            tasks = list(self.collection.find(query))
            return tasks
        except Exception as e:
            print(f"Error retrieving filtered tasks: {e}")
            return []

    def getTaskByID(self, taskID: str) -> dict:
        """Retrieve a specific task by taskID.
        
        Args:
            taskID: the unique task identifier
            
        Returns:
            Dictionary containing the task data or empty dict if not found
        """
        try:
            task = self.collection.find_one({"taskID": taskID})
            if task:
                return task
            else:
                print(f"No task found with ID {taskID}.")
                return {}
        except Exception as e:
            print(f"Error retrieving task: {e}")
            return {}

    def updateTask(self, taskID: str, updateData: dict) -> bool:
        """Update a specific task with new data.
        
        Args:
            taskID: the unique task identifier
            updateData: dictionary containing fields to update
            
        Returns:
            True if update was successful, False otherwise
        """
        try:
            result = self.collection.update_one(
                {"taskID": taskID},
                {"$set": updateData}
            )
            if result.matched_count > 0:
                print(f"Task {taskID} updated successfully.")
                return True
            else:
                print(f"No task found with ID {taskID}.")
                return False
        except Exception as e:
            print(f"Error updating task: {e}")
            return False

    def updTaskComplete(self, taskID: str) -> bool:
        """Update a specific task status to 'Completed'.
        
        Args:
            taskID: the unique task identifier
            
        Returns:
            True if update was successful, False otherwise
        """
        try:
            result = self.collection.update_one(
                {"taskID": taskID},
                {"$set": {"taskStatus": "Completed"}}
            )
            if result.matched_count > 0:
                print(f"Task {taskID} marked as Completed.")
                return True
            else:
                print(f"No task found with ID {taskID}.")
                return False
        except Exception as e:
            print(f"Error updating task status: {e}")
            return False

    def deleteTask(self, taskID: str) -> bool:
        """Delete a specific task from the database.
        
        Args:
            taskID: the unique task identifier
            
        Returns:
            True if deletion was successful, False otherwise
        """
        try:
            result = self.collection.delete_one({"taskID": taskID})
            if result.deleted_count > 0:
                print(f"Task {taskID} deleted successfully.")
                return True
            else:
                print(f"No task found with ID {taskID}.")
                return False
        except Exception as e:
            print(f"Error deleting task: {e}")
            return False
