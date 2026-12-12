from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from controller.app.db.database import get_db
from controller.app.models.node import Node

router = APIRouter(prefix="/nodes", tags=["Nodes"])


# Data received from a node
class NodeRegistration(BaseModel):
    node_id: str
    node_type: str
    host_address: str
    service_port: int
    service_name: str
    protocol: str


# Register a new node
@router.post("/register")
def register_node(data: NodeRegistration, db: Session = Depends(get_db)):

    existing_node = db.query(Node).filter(
        Node.node_id == data.node_id
    ).first()

    if existing_node:
        raise HTTPException(
            status_code=409,
            detail="Node already registered"
        )

    new_node = Node(
        node_id=data.node_id,
        node_type=data.node_type,
        host_address=data.host_address,
        service_port=data.service_port,
        service_name=data.service_name,
        protocol=data.protocol,
        status="offline"
    )

    db.add(new_node)
    db.commit()
    db.refresh(new_node)

    return {
        "message": "Node registered successfully",
        "node_id": new_node.node_id
    }