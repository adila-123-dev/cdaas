from sqlalchemy import Column, Integer, String
from controller.app.db.database import Base


class Node(Base):
    __tablename__ = "nodes"

    id = Column(Integer, primary_key=True, index=True)
    node_id = Column(String, unique=True, nullable=False)
    node_type = Column(String, nullable=False)
    host_address = Column(String, nullable=False)
    service_port = Column(Integer, nullable=False)
    service_name = Column(String, nullable=False)
    protocol = Column(String, nullable=False)
    status = Column(String, default="offline")