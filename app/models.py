from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    tasks = relationship("Task", back_populates="project", cascade="all, delete")

    def __repr__(self):
        return f"<Project {self.id}: {self.name}>"


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    tasks = relationship("Task", back_populates="category", cascade="all, delete")

    def __repr__(self):
        return f"<Category {self.id}: {self.name}>"


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    description = Column(String, nullable=False)
    status = Column(String, default="Pending")

    project_id = Column(Integer, ForeignKey("projects.id"))
    category_id = Column(Integer, ForeignKey("categories.id"))

    project = relationship("Project", back_populates="tasks")
    category = relationship("Category", back_populates="tasks")

    def __repr__(self):
        return (f"<Task {self.id}: {self.description} "
                f"Status={self.status}, Project={self.project_id}, Category={self.category_id}>")
