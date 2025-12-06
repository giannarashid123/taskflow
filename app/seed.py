cat > seed.py << 'EOF'
from app.database import init_db, Session
from app.models import Project, Category, Task

# Initialize database
init_db()

session = Session()

# Sample Projects
projects = [Project(name="Website Redesign"), Project(name="Mobile App"), Project(name="Marketing Campaign")]

# Sample Categories
categories = [Category(name="Development"), Category(name="Design"), Category(name="Testing")]

# Add Projects and Categories
session.add_all(projects + categories)
session.commit()

# Sample Tasks
tasks = [
    Task(description="Create homepage layout", project_id=projects[0].id, category_id=categories[1].id),
    Task(description="Implement login API", project_id=projects[1].id, category_id=categories[0].id),
    Task(description="Test signup flow", project_id=projects[1].id, category_id=categories[2].id),
    Task(description="Prepare marketing slides", project_id=projects[2].id, category_id=categories[1].id)
]

session.add_all(tasks)
session.commit()

print("✅ Sample data added to database.")
EOF
