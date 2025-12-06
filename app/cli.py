from tabulate import tabulate
from .database import Session
from .models import Project, Category, Task

class CLI:

    def __init__(self):
        self.session = Session()

    def menu(self):
        while True:
            print("\n=== TASKFLOW CLI ===")
            print("1. Create Project")
            print("2. Create Category")
            print("3. Create Task")
            print("4. View Tasks")
            print("5. Update Task Status")
            print("6. Delete Task")
            print("7. Quit")

            choice = input("Choose option: ")

            match choice:
                case "1": self.create_project()
                case "2": self.create_category()
                case "3": self.create_task()
                case "4": self.view_tasks()
                case "5": self.update_status()
                case "6": self.delete_task()
                case "7": 
                    print("Goodbye!")
                    break
                case _: print("Invalid choice!")

    def create_project(self):
        name = input("Project name: ")
        project = Project(name=name)
        self.session.add(project)
        self.session.commit()
        print("Project created!")

    def create_category(self):
        name = input("Category name: ")
        category = Category(name=name)
        self.session.add(category)
        self.session.commit()
        print("Category created!")

    def create_task(self):
        desc = input("Task description: ")

        projects = self.session.query(Project).all()
        categories = self.session.query(Category).all()

        print("\nAvailable Projects:")
        for p in projects: print(p.id, p.name)

        proj_id = int(input("Select project ID: "))

        print("\nAvailable Categories:")
        for c in categories: print(c.id, c.name)

        cat_id = int(input("Select category ID: "))

        task = Task(description=desc, project_id=proj_id, category_id=cat_id)
        self.session.add(task)
        self.session.commit()
        print("Task added!")

    def view_tasks(self):
        tasks = self.session.query(Task).all()
        table = [[t.id, t.description, t.status, t.project.name, t.category.name] 
                 for t in tasks]
        print(tabulate(table, headers=["ID", "Description", "Status", "Project", "Category"]))

    def update_status(self):
        tid = int(input("Task ID to update: "))
        task = self.session.query(Task).get(tid)
        if not task:
            print("Task not found.")
            return
        status = input("New status (Pending/Done): ")
        task.status = status
        self.session.commit()
        print("Status updated!")

    def delete_task(self):
        tid = int(input("Task ID to delete: "))
        task = self.session.query(Task).get(tid)
        if task:
            self.session.delete(task)
            self.session.commit()
            print("Task deleted!")
        else:
            print("Task not found.")
