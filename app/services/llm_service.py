from typing import Dict
import os
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from app.agents.prompt_templates import SYSTEM_PROMPT, USER_PROMPT
from app.core.logging import setup_logging

logger = setup_logging()

# A very simple in-memory store keyed by conversation_id
_MEMORY_REGISTRY: Dict[str, ConversationBufferMemory] = {}


def get_memory(conversation_id: str) -> ConversationBufferMemory:
    try:
        if conversation_id not in _MEMORY_REGISTRY:
            _MEMORY_REGISTRY[conversation_id] = ConversationBufferMemory(
                input_key="scope_of_work",
                memory_key="chat_history",
                return_messages=True
            )
        return _MEMORY_REGISTRY[conversation_id]
    except Exception:
        logger.exception("Error accessing conversation memory for %s", conversation_id)
        raise


def get_llm(temperature: float = 0) -> ChatOpenAI:
    try:
        openai_api_key = os.getenv('OPEN_AI_KEY')
        if not openai_api_key:
            raise ValueError('OPEN_AI_KEY environment variable is not set.')
        return ChatOpenAI(
            openai_api_key=openai_api_key,
            model="gpt-4o-mini",   # pick what you have access to
            temperature=temperature,
        )
    except Exception:
        logger.exception("Failed to initialize ChatOpenAI client")
        raise


def build_prompt():
    try:
        system = SystemMessagePromptTemplate.from_template(SYSTEM_PROMPT)
        human = HumanMessagePromptTemplate.from_template(USER_PROMPT)
        return ChatPromptTemplate.from_messages([system, human])
    except Exception:
        logger.exception("Failed to build LLM prompt template")
        raise
