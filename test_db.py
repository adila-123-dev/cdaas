from controller.app.db.database import engine, Base
from controller.app.models.node import Node

# Create all tables registered with Base
Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")