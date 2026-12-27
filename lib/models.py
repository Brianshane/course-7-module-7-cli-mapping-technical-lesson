# lib/models.py

# TODO: Define a Task class
class Task:
    def __init__(self, title):
        # TODO: Store the title
        self.title =title
        # TODO: Initialize completed state to False
        self.complete=False

    def complete(self):
        # TODO: Set completed to True
        self.complete=True
        # TODO: Print confirmation message
        print("task  is completed")


# TODO: Define a User class
class User:
    def __init__(self, name):
        # TODO: Store the user's name
        self.name =name
        # TODO: Initialize an empty task list
        self.task = []

    def add_task(self, task):
        # TODO: Append task to the user's task list
        self.task.append(task)
        # TODO: Print confirmation message
        print(f"{task} has been added")

    def get_task_by_title(self, title):
        # TODO: Return the task matching the title if it exists
       for task in self.task:
         if task.title == title:
            return task
         else:
            return None
        # TODO: Return None if not found
        
