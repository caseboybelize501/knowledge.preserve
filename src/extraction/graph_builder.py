from neo4j import GraphDatabase
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

# Neo4j connection (in production, load from config)
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "password"

# Initialize driver
driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

async def build_knowledge_graph(knowledge_object: Dict[str, Any]) -> bool:
    try:
        # Extract techniques and relationships
        techniques = knowledge_object.get("knowledge_graph", {}).get("techniques", [])
        relationships = knowledge_object.get("knowledge_graph", {}).get("relationships", [])
        
        with driver.session() as session:
            # Create technique nodes
            for technique in techniques:
                session.run(
                    """
                    MERGE (t:Technique {id: $technique_id})
                    SET t.name = $name, t.description = $description
                    """,
                    technique_id=technique.get("id", ""),
                    name=technique.get("name", "Unknown Technique"),
                    description=technique.get("description", "")
                )
            
            # Create relationships between techniques
            for relationship in relationships:
                session.run(
                    """
                    MATCH (t1:Technique {id: $source_id}), (t2:Technique {id: $target_id})
                    MERGE (t1)-[r:RELATED_TO]->(t2)
                    SET r.type = $type, r.description = $description
                    """,
                    source_id=relationship.get("source", ""),
                    target_id=relationship.get("target", ""),
                    type=relationship.get("type", "unknown"),
                    description=relationship.get("description", "")
                )
            
        return True
    except Exception as e:
        logger.error(f"Graph building error: {e}")
        return False