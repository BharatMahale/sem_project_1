
import os
from django.conf import settings
try:
    from openai import OpenAI
    _HAS_OPENAI = True
except Exception:
    _HAS_OPENAI = False
    OpenAI = None
SYSTEM_SUGGEST = ("You are a helpful resume assistant. Be concise. Return bullet suggestions and ATS keywords.")
SYSTEM_REWRITE = ("You are a professional resume editor. Rewrite the provided text in concise, professional English.")
def _client():
    if not _HAS_OPENAI:
        raise RuntimeError("openai package not installed. Install with: pip install openai")
    key = settings.OPENAI_API_KEY
    if not key:
        raise RuntimeError("OPENAI_API_KEY missing. Put it in .env at project root.")
    return OpenAI(api_key=key)
def suggest_for(role: str, objective: str, skills_text: str, experience_text: str):
    client = _client()
    content = f"Role: {role}\nObjective: {objective}\nSkills: {skills_text}\nExperience: {experience_text}\nReturn JSON with 'suggestions' and 'keywords'."
    resp = client.chat.completions.create(model=settings.OPENAI_MODEL, messages=[{"role":"system","content":SYSTEM_SUGGEST},{"role":"user","content":content}], temperature=0.4)
    txt = resp.choices[0].message.content
    import json, re
    try:
        return json.loads(txt)
    except Exception:
        m = re.search(r'\{[\s\S]*\}', txt)
        if m:
            try: return json.loads(m.group(0))
            except Exception: pass
    return {"suggestions":[txt.strip()], "keywords":[]}
def rewrite_text(text: str):
    client = _client()
    resp = client.chat.completions.create(model=settings.OPENAI_MODEL, messages=[{"role":"system","content":SYSTEM_REWRITE},{"role":"user","content":text}], temperature=0.3)
    return resp.choices[0].message.content.strip()
