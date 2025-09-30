from typing import Dict, Any, List
from app.db.pinecone_client import get_pinecone_index
from app.services.rag_services.embeddings_service import get_embedding
from app.core.logging import setup_logging
import os


logger = setup_logging()



def upsert_project(project: Dict[str, Any]):
    """
    Create embedding and store project in Pinecone
    """
    try:
        INDEX_NAME = os.getenv("PINE_CONE_PROJECT_NAME")
        index = get_pinecone_index(INDEX_NAME)

        project_id = project.get("title", "").replace(" ", "_").lower()
        scope = project["scope_of_work"]

        embedding = get_embedding(scope)

        metadata = {
            "title": project["title"],
            "category":project["category"],
            "objective":project["objective"],
            "required_capacity": project["required_capacity"],
            "priority": project["priority"],
            "risk_level": project["risk_level"],
            "impact_area": project["impact_area"],
            "equipment_lead_time_days": project["equipment_lead_time_days"],
            "project_start_date":project["project_start_date"],
            "project_end_date": project["project_end_date"],
            "project_budget_usd": project["project_budget_usd"],
        }

        index.upsert([
            (project_id, embedding, metadata)
        ])

        return {"status": "success", "id": project_id}
    except Exception:
        logger.exception("Failed to upsert project '%s' into Pinecone", project.get("title", "unknown"))
        raise


def search_similar_projects(query: str, top_k: int = 3) -> Dict[str, Any]:
    try:
        INDEX_NAME = os.getenv("PINE_CONE_PROJECT_NAME")
        index = get_pinecone_index(INDEX_NAME)
        logger.debug("Using Pinecone index: %s", INDEX_NAME)

        qvec = get_embedding(query)
        logger.debug("Generated query embedding with %d dimensions", len(qvec))
        return index.query(vector=qvec, top_k=top_k, include_metadata=True)
    except Exception:
        logger.exception("Failed while searching similar projects for query '%s'", query)
        raise


def format_retrieved_context(pinecone_results: Dict[str, Any]) -> str:
    if not pinecone_results or not pinecone_results.get("matches"):
        return "(no close matches found)"
    lines: List[str] = []
    for m in pinecone_results["matches"]:
        md = m.get("metadata", {}) or {}
        title = md.get("title", "Unknown")
        priority = md.get("priority", "Unknown")
        risk = md.get("risk_level", "Unknown")
        areas = md.get("impact_areas", [])
        project_budget_usd = md.get("project_budget_usd", [])
        score = m.get("score", 0.0)
        lines.append(f"- title: {title} | priority: {priority} | risk: {risk} | impact_areas: {areas} | score: {score:.3f}| project_budget_usd: {project_budget_usd}")
    logger.debug("pinecone context lines: %s", lines)
    return "\n".join(lines)
