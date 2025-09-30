import json
from pathlib import Path
from app.services.rag_services.vector_service import upsert_project
from app.core.logging import setup_logging

logger = setup_logging()


def load_projects_from_file(filepath: str = "app/db/data/dummy_projects_with_id.json"):
    """
    Load JSON file with project data
    """
    file_path = Path(filepath)
    try:
        if not file_path.exists():
            raise FileNotFoundError(f"Data file not found at {filepath}")

        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        logger.exception("Project data file missing at %s", filepath)
        raise
    except json.JSONDecodeError:
        logger.exception("Failed to decode project data from %s", filepath)
        raise
    except Exception:
        logger.exception("Unexpected error loading project data from %s", filepath)
        raise


def saveDataPinecone():
    """
    Load projects and store them in Pinecone
    """
    try:
        projects = load_projects_from_file()
    except Exception:
        logger.exception("Failed to load projects before Pinecone sync")
        raise

    results = []

    for project in projects:
        try:
            result = upsert_project(project)
            results.append(result)
        except Exception:
            logger.exception("Failed to upsert project '%s' during Pinecone sync", project.get("title", "unknown"))
            raise

    return results


def singleProjectSuggestions():
    return {"message": "This is a placeholder for single project suggestions."}
