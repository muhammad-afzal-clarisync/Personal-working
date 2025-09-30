import json
from typing import Any, Dict, Tuple
from langchain.chains import LLMChain
from app.services.llm_service import get_llm, get_memory, build_prompt
from app.services.rag_services.vector_service import search_similar_projects, format_retrieved_context
from app.core.logging import setup_logging


logger = setup_logging()

def _extract_sections(text: str) -> Tuple[str, Dict[str, Any]]:
    """
    Parse the model output which contains:
      assistant_message:
      <text>

      result_json:
      {...}
    Robustly pull the JSON block.
    """
    # Find the JSON object in the output
    start = text.find("{")
    end   = text.rfind("}")
    assistant_message = text
    result = {"priority": None, "risk_level": None, "impact_areas": []}
    if start != -1 and end != -1 and end > start:
        json_str = text[start:end+1]
        try:
            parsed = json.loads(json_str)
            result = parsed
            # assistant_message is whatever precedes the JSON block (trim labels)
            assistant_message = text[:start].strip()
            # strip the label if present
            prefix = "assistant_message:"
            if assistant_message.lower().startswith(prefix):
                assistant_message = assistant_message[len(prefix):].strip()
        except Exception:
            pass
    return assistant_message, result

def analyze_project(conversation_id: str, title: str, scope_of_work: str) -> Dict[str, Any]:
    # 1) Retrieve similar examples from Pinecone
    logger.debug("🚀 FastAPI app starting up")
    search = search_similar_projects(scope_of_work, top_k=3)
    logger.debug(f"vector searc: {search}")
    retrieved_context = format_retrieved_context(search)
    
    # 2) Build LLM prompt (always call LLM, even if we have matches)
    llm = get_llm(temperature=0)
    memory = get_memory(conversation_id)
    prompt = build_prompt()
    chain = LLMChain(llm=llm, prompt=prompt, memory=memory, verbose=False)

    raw = chain.run(
        title=title,
        scope_of_work=scope_of_work,
        retrieved_context=retrieved_context,
        chat_history=memory.buffer  # for transparency, though memory already injects messages
    )
    logger.debug("raw: {raw}")

    # 3) Split into (assistant_message, result_json)
    assistant_message, result_json = _extract_sections(raw)
    logger.debug("assistant message: {assistant_message}")
    # 4) Collect sources (for UI)
    sources = []
    if search and search.get("matches"):
        for m in search["matches"]:
            md = m.get("metadata", {}) or {}
            sources.append({
                "title": md.get("title"),
                "priority": md.get("priority"),
                "risk_level": md.get("risk_level"),
                "impact_areas": md.get("impact_areas"),
                "score": m.get("score")
            })

    return {
        "message": assistant_message,
        "result": result_json,
        "sources": sources
    }
