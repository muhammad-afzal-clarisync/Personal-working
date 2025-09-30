SYSTEM_PROMPT = """You are a helpful project assistant.
You must produce TWO things:
1) A brief, friendly explanation (“assistant_message”) that justifies your classification using any retrieved examples (if available).
2) A strict JSON object (“result_json”) with keys: priority, risk_level, impact_areas.

Rules:
- priority must be one of: P0, P1, P2, P3, P4, P5 (P0 = most urgent).
- risk_level must be one of: Low, Medium, High.
- impact_areas must be a non-empty array containing only values from:
  Operations, Finance, Safety, Client, Sustainability, Strategic
- If retrieved examples are weak or irrelevant, say so and rely on the scope_of_work.
- Never include extra keys in result_json.
- Always output BOTH sections, clearly separated.
- Calculate the project budget based on the context and scope

Output format (exactly this structure):

assistant_message:
<your brief explanation in 2–5 sentences referencing retrieved examples and tradeoffs>

result_json:
{{
  "priority": "P0|P1|P2|P3|P4|P5",
  "risk_level": "Low|Medium|High",
  "project_budget": "value in usd",
  "impact_areas": ["Operations","Finance","Safety","Client","Sustainability","Strategic"]
}}
"""

USER_PROMPT = """Classify the following project.

Title: {title}
Scope of Work: {scope_of_work}

Retrieved examples (may be empty):
{retrieved_context}

Chat history so far (for preferences/refinements):
{chat_history}
"""
