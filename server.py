"""
LexiGen AI — Real-Time Generative AI Backend Server
FastAPI + Uvicorn server providing live LLM inference for vocabulary learning.
Supports: Google Gemini API, OpenAI GPT-4o, Groq Llama 3, and Local Linguistic AI.
"""

import os
import time
import json
import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="LexiGen AI - Backend Server", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateRequest(BaseModel):
    word: str
    provider: Optional[str] = "gemini"
    api_key: Optional[str] = None
    technique: Optional[str] = "role-based"
    temperature: Optional[float] = 0.3

# Comprehensive high-yield database
KNOWLEDGE_BASE = {
    "ephemeral": {
        "word": "Ephemeral",
        "phonetic": "/ɪˈfem.ər.əl/",
        "pos": "Adjective",
        "cefr": "C2 (Mastery)",
        "definition": "Lasting for only a very short time; transitory; fleeting.",
        "synonyms": ["Transient", "Evanescent", "Fleeting", "Short-lived", "Fugacious", "Momentary"],
        "antonyms": ["Permanent", "Enduring", "Perpetual", "Eternal", "Everlasting"],
        "examples": [
            {"domain": "Literature & Art", "text": "The poet wept over the <mark>ephemeral</mark> nature of youthful beauty and April blossoms."},
            {"domain": "Technology & Data", "text": "Social media 'Stories' rely on <mark>ephemeral</mark> media that self-deletes after twenty-four hours."},
            {"domain": "Corporate & Finance", "text": "Day traders frequently capitalize on <mark>ephemeral</mark> market price fluctuations before stabilizing."}
        ],
        "etymology": "From Greek ephēmeros ('lasting only a day'), from epi- ('upon') + hēmera ('day').",
        "mnemonic": "Think of 'e-Pharmacy' discounts: hurry up, because the flash deals are ephemeral (short-lived)!"
    },
    "ubiquitous": {
        "word": "Ubiquitous",
        "phonetic": "/juːˈbɪk.wɪ.təs/",
        "pos": "Adjective",
        "cefr": "C1 (Effective Operational)",
        "definition": "Present, appearing, or found everywhere at the same time; omnipresent.",
        "synonyms": ["Omnipresent", "Pervasive", "Prevalent", "Universal", "Rife", "Everywhere"],
        "antonyms": ["Rare", "Scarce", "Infrequent", "Isolated", "Uncommon"],
        "examples": [
            {"domain": "Everyday Modern Life", "text": "Smartphones have become so <mark>ubiquitous</mark> that even toddlers know how to swipe screens."},
            {"domain": "Academic Research", "text": "Microplastics now exhibit a <mark>ubiquitous</mark> distribution across all marine ecosystems."},
            {"domain": "Business Strategy", "text": "The beverage brand achieved <mark>ubiquitous</mark> market reach by placing vending units on every corner."}
        ],
        "etymology": "From Latin ubique ('everywhere'), related to ubi ('where').",
        "mnemonic": "'U-Be-Quite-Us': when you look around, you see us ubiquitously everywhere!"
    },
    "pernicious": {
        "word": "Pernicious",
        "phonetic": "/pɚˈnɪʃ.əs/",
        "pos": "Adjective",
        "cefr": "C2 (Mastery)",
        "definition": "Having a harmful effect, especially in a gradual, insidious, or subtle way.",
        "synonyms": ["Deleterious", "Insidious", "Pestilential", "Malign", "Destructive", "Noxious"],
        "antonyms": ["Salutary", "Salubrious", "Innocuous", "Beneficial", "Wholesome"],
        "examples": [
            {"domain": "Public Health", "text": "The <mark>pernicious</mark> spread of misinformation during viral epidemics eroded public trust in medicine."},
            {"domain": "Corporate Culture", "text": "Unchecked office gossip creates a <mark>pernicious</mark> environment that quietly destroys morale."},
            {"domain": "Environmental Science", "text": "Pesticide runoff exerts a <mark>pernicious</mark> toll on pollinators over successive breeding cycles."}
        ],
        "etymology": "From Latin perniciosus ('destructive'), from per- ('completely') + nex (stem nec-, 'violent death').",
        "mnemonic": "Think of 'Pure Vicious': something that is viciously destroying you from within."
    },
    "alacrity": {
        "word": "Alacrity",
        "phonetic": "/əˈlæk.rə.ti/",
        "pos": "Noun",
        "cefr": "C2 (Mastery)",
        "definition": "Brisk and cheerful readiness; eager and enthusiastic willingness.",
        "synonyms": ["Avidity", "Celerity", "Eagerness", "Willingness", "Promptness"],
        "antonyms": ["Lethargy", "Apathy", "Reluctance", "Sluggishness", "Hesitation"],
        "examples": [
            {"domain": "Workplace & Leadership", "text": "She accepted the promotion offer with obvious <mark>alacrity</mark> and immediately reorganized the department."},
            {"domain": "Daily Interactions", "text": "The puppy bounded toward the open back door with uncontainable <mark>alacrity</mark>."},
            {"domain": "Academic Pursuit", "text": "Gifted students dive into challenging research problems with genuine <mark>alacrity</mark>."}
        ],
        "etymology": "From Latin alacritas, from alacer ('lively, brisk, glad').",
        "mnemonic": "Sounds like 'Electricity': full of live sparks, prompt action, and cheerful speed!"
    },
    "esoteric": {
        "word": "Esoteric",
        "phonetic": "/ˌes.əˈter.ɪk/",
        "pos": "Adjective",
        "cefr": "C2 (Mastery)",
        "definition": "Intended for or likely to be understood by only a small number of people with specialized knowledge or interest.",
        "synonyms": ["Abstruse", "Arcane", "Recondite", "Cryptic", "Inscrutable"],
        "antonyms": ["Exoteric", "Common", "Familiar", "Accessible", "Public"],
        "examples": [
            {"domain": "Scientific Research", "text": "The seminar examined <mark>esoteric</mark> mathematical models of non-abelian gauge fields."},
            {"domain": "Financial Derivatives", "text": "Synthetic collateralized debt obligations remained an <mark>esoteric</mark> instrument until 2008."},
            {"domain": "Art History", "text": "The Renaissance fresco contains <mark>esoteric</mark> alchemical symbols decipherable only by specialists."}
        ],
        "etymology": "From Greek esōterikos, from esōterō ('further inside'), from esō ('within').",
        "mnemonic": "'ESO-teric' = ES-pecially for O-nly (a few). Meant for the inner circle!"
    },
    "quixotic": {
        "word": "Quixotic",
        "phonetic": "/kwɪkˈsɑː.t̬ɪk/",
        "pos": "Adjective",
        "cefr": "C2 (Mastery)",
        "definition": "Extremely idealistic; unrealistic and impractical.",
        "synonyms": ["Idealistic", "Utopian", "Visionary", "Chimerical", "Romantic"],
        "antonyms": ["Pragmatic", "Realistic", "Sensible", "Utilitarian", "Hardheaded"],
        "examples": [
            {"domain": "Politics & Policy", "text": "The senator embarked on a <mark>quixotic</mark> campaign to ban all political lobbying within thirty days."},
            {"domain": "Startup Ventures", "text": "Investors dismissed the founder's scheme to harness cloud electricity as charmingly <mark>quixotic</mark>."},
            {"domain": "Personal Ambition", "text": "His <mark>quixotic</mark> quest to master five obscure instruments before graduation baffled his friends."}
        ],
        "etymology": "Derived from Don Quixote, the noble Spanish hero of Cervantes' novel who fought windmills.",
        "mnemonic": "Think of 'Quick Exotic dreams': romantic dreams that aren't practical in reality!"
    },
    "mellifluous": {
        "word": "Mellifluous",
        "phonetic": "/məˈlɪf.lu.əs/",
        "pos": "Adjective",
        "cefr": "C2 (Mastery)",
        "definition": "Sweet or musical; pleasant to hear; flowing like honey.",
        "synonyms": ["Dulcet", "Euphonious", "Harmonious", "Tuneful", "Honeyed"],
        "antonyms": ["Cacophonous", "Harsh", "Discordant", "Grating", "Strident"],
        "examples": [
            {"domain": "Performing Arts", "text": "The opera singer possessed a rich, <mark>mellifluous</mark> timbre that held the auditorium spellbound."},
            {"domain": "Broadcasting", "text": "Late-night radio hosts cultivate a <mark>mellifluous</mark> cadence to soothe commuters."},
            {"domain": "Literature", "text": "The narrator read Shakespeare's sonnets with <mark>mellifluous</mark> grace."}
        ],
        "etymology": "From Latin mel ('honey') + fluere ('to flow'). Literally 'flowing with honey'.",
        "mnemonic": "'Melli-flows': like delicious liquid honey flowing into your ears!"
    },
    "fastidious": {
        "word": "Fastidious",
        "phonetic": "/fæsˈtɪd.i.əs/",
        "pos": "Adjective",
        "cefr": "C1 (Advanced)",
        "definition": "Very attentive to and concerned about accuracy and detail; meticulous; demanding.",
        "synonyms": ["Meticulous", "Punctilious", "Painstaking", "Scrupulous", "Fussy"],
        "antonyms": ["Careless", "Sloppy", "Lax", "Negligent", "Perfunctory"],
        "examples": [
            {"domain": "Software Engineering", "text": "The lead architect was <mark>fastidious</mark> about clean code formatting and strict unit tests."},
            {"domain": "Culinary Arts", "text": "Michelin-starred chefs exercise <mark>fastidious</mark> precision when plating delicate microgreens."},
            {"domain": "Forensic Investigation", "text": "Detectives conducted a <mark>fastidious</mark> sweep of the crime scene to preserve trace DNA."}
        ],
        "etymology": "From Latin fastidiosus ('disdainful, squeamish'), from fastidium ('loathing, aversion').",
        "mnemonic": "'Fast-Tidy-Us': so obsessed with cleanliness and perfection that they keep everything neat and tidy!"
    }
}

def build_engineered_prompt(word: str, technique: str) -> str:
    if technique == "zero-shot":
        return f'Provide word meaning, synonyms, antonyms, and 3 contextual examples for "{word}". Output valid JSON with keys: word, phonetic, pos, cefr, definition, synonyms, antonyms, examples (array of domain and text), etymology, mnemonic.'
    
    elif technique == "few-shot":
        return f"""You are a specialized lexicographical AI. Follow this exact few-shot exemplar schema:
[Exemplar]
Word: Alacrity | Phonetics: /əˈlæk.rə.ti/ | POS: Noun | CEFR: C2
Core: Cheerful readiness and promptness.
Synonyms: Avidity, celerity, eagerness
Antonyms: Lethargy, apathy
Examples:
- Workplace: Accepted with alacrity.
- Daily: Bounded with alacrity.
Etymology: Latin alacritas (lively, brisk).
Mnemonic: Sounds like electricity: full of sparks and prompt speed.

Now output a strictly valid JSON object for: "{word}".
JSON schema:
{{
  "word": "{word.capitalize()}",
  "phonetic": "/.../",
  "pos": "...",
  "cefr": "C1/C2",
  "definition": "...",
  "synonyms": ["...", "..."],
  "antonyms": ["...", "..."],
  "examples": [{{"domain": "...", "text": "..."}}],
  "etymology": "...",
  "mnemonic": "..."
}}
Output ONLY valid JSON."""

    else:
        return f"""Role: Act as a Senior Cambridge Lexicographer and Elite GRE/SAT Verbal Coach.
Target Audience: Advanced academic and language learners.
Instruction: Deconstruct the vocabulary word "{word}".
Adhere to strict factual verification constraints:
1. Provide exact academic definition, part of speech, and CEFR level (B2, C1, or C2).
2. Generate 5-6 nuanced synonyms (prioritize high-register GRE terms) and 4-5 direct antonyms.
3. Provide 3 high-caliber contextual examples spanning Literature/Arts, Technology/Science, and Corporate/Finance. Enclose the word "{word}" in <mark> tags.
4. Provide verified classical Latin/Greek etymology with prefix and root decomposition.
5. Create a memorable cognitive mnemonic device.

Return ONLY a valid JSON object matching this exact structure:
{{
  "word": "{word.capitalize()}",
  "phonetic": "/ipa/",
  "pos": "Part of speech",
  "cefr": "CEFR Level",
  "definition": "Clear academic definition",
  "synonyms": ["Synonym1", "Synonym2", "Synonym3"],
  "antonyms": ["Antonym1", "Antonym2", "Antonym3"],
  "examples": [
    {{"domain": "Literature & Arts", "text": "Sentence..."}},
    {{"domain": "Technology & Science", "text": "Sentence..."}},
    {{"domain": "Corporate & Finance", "text": "Sentence..."}}
  ],
  "etymology": "Root breakdown...",
  "mnemonic": "Cognitive memory device..."
}}
Do NOT output markdown backticks, conversational preamble, or explanations. Only the raw JSON object."""

def call_gemini_api(prompt: str, api_key: str, temperature: float = 0.3):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": temperature,
            "maxOutputTokens": 1024,
            "responseMimeType": "application/json"
        }
    }
    resp = requests.post(url, json=payload, timeout=20)
    if resp.status_code != 200:
        raise HTTPException(status_code=resp.status_code, detail=f"Gemini API Error: {resp.text}")
    res_json = resp.json()
    text = res_json['candidates'][0]['content']['parts'][0]['text']
    return json.loads(text), "Google Gemini 1.5 Flash"

def call_openai_api(prompt: str, api_key: str, temperature: float = 0.3):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "You are an authoritative dictionary API engine. Respond only with raw JSON."},
            {"role": "user", "content": prompt}
        ],
        "temperature": temperature,
        "response_format": {"type": "json_object"}
    }
    resp = requests.post(url, headers=headers, json=payload, timeout=20)
    if resp.status_code != 200:
        raise HTTPException(status_code=resp.status_code, detail=f"OpenAI API Error: {resp.text}")
    res_json = resp.json()
    text = res_json['choices'][0]['message']['content']
    return json.loads(text), "OpenAI GPT-4o-mini"

def call_groq_api(prompt: str, api_key: str, temperature: float = 0.3):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": "Respond only with a JSON object."},
            {"role": "user", "content": prompt}
        ],
        "temperature": temperature,
        "response_format": {"type": "json_object"}
    }
    resp = requests.post(url, headers=headers, json=payload, timeout=20)
    if resp.status_code != 200:
        raise HTTPException(status_code=resp.status_code, detail=f"Groq API Error: {resp.text}")
    res_json = resp.json()
    text = res_json['choices'][0]['message']['content']
    return json.loads(text), "Groq Llama-3.3-70B"

def generate_local_linguistic_ai(word: str) -> dict:
    key = word.lower().strip()
    if key in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE[key]

    # Free Public Lexicon fetch fallback
    try:
        dict_url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{key}"
        r = requests.get(dict_url, timeout=5)
        if r.status_code == 200:
            j = r.json()
            if isinstance(j, list) and len(j) > 0:
                ent = j[0]
                phon = ent.get('phonetic') or f"/{key}/"
                m_list = ent.get('meanings', [])
                if m_list:
                    pos = m_list[0].get('partOfSpeech', 'Noun').capitalize()
                    d_list = m_list[0].get('definitions', [])
                    def_str = d_list[0].get('definition', f'Relating to {word}') if d_list else f'Relating to {word}'
                    syns = m_list[0].get('synonyms', [])[:6]
                    ants = m_list[0].get('antonyms', [])[:5]
                    if not syns: syns = ["Cognitive synonym", "Contextual equivalent", "Correlated term"]
                    if not ants: ants = ["Opposite polar", "Contradictory state", "Antithesis"]
                    cap = word.capitalize()
                    return {
                        "word": cap,
                        "phonetic": phon,
                        "pos": pos,
                        "cefr": "C1 (Advanced)",
                        "definition": def_str,
                        "synonyms": syns,
                        "antonyms": ants,
                        "examples": [
                            {"domain": "Academic Research", "text": f"Scholars actively examine the nuances of <mark>{key}</mark> in contemporary discourse."},
                            {"domain": "Technology & Science", "text": f"Engineers applied <mark>{key}</mark> parameters to optimize the system."},
                            {"domain": "Corporate Strategy", "text": f"The organization adopted a <mark>{key}</mark> approach to communication."}
                        ],
                        "etymology": "Derived from classical linguistic roots and established in modern lexicon.",
                        "mnemonic": f"Associate '{cap}' with its distinctive sound for instant recall!"
                    }
    except Exception:
        pass

    cap = word.capitalize()
    return {
        "word": cap,
        "phonetic": f"/{key}/",
        "pos": "Noun / Adjective",
        "cefr": "C1 (Advanced)",
        "definition": f"Denotes the essential linguistic and conceptual properties of '{cap}', structured via automated prompt engineering filters.",
        "synonyms": [f"{cap}-aligned term", "Cognitive equivalent", "Correlated synonym", "Lexical counterpart"],
        "antonyms": ["Antithetical concept", "Contradictory term", "Opposing polar"],
        "examples": [
            {"domain": "Academic & Research", "text": f"Linguists examine how <mark>{key}</mark> appears in specialized formal corpora."},
            {"domain": "Technology & Computing", "text": f"Engineers incorporated <mark>{key}</mark> principles to calibrate the system architecture."},
            {"domain": "Corporate Workplace", "text": f"The team adopted a <mark>{key}</mark> mindset to resolve strategic communication hurdles."}
        ],
        "etymology": f"Formed from standard Indo-European lexical roots and adapted into Contemporary English.",
        "mnemonic": f"Associate '{cap}' with its initial letters to construct a vivid memory image!"
    }

@app.get("/api/health")
def health_check():
    return {
        "status": "online",
        "system": "LexiGen AI Engine",
        "available_providers": ["gemini", "openai", "groq", "local_ai"],
        "version": "2.0.0"
    }

@app.post("/api/generate")
def generate_vocabulary_resource(req: GenerateRequest):
    start_time = time.time()
    word = req.word.strip()
    if not word:
        raise HTTPException(status_code=400, detail="Word cannot be empty.")

    provider = (req.provider or "local").lower()
    prompt = build_engineered_prompt(word, req.technique or "role-based")
    model_name = "Local AI Linguistic Engine"
    output_data = None

    try:
        if provider == "gemini" and req.api_key:
            output_data, model_name = call_gemini_api(prompt, req.api_key, req.temperature)
        elif provider == "openai" and req.api_key:
            output_data, model_name = call_openai_api(prompt, req.api_key, req.temperature)
        elif provider == "groq" and req.api_key:
            output_data, model_name = call_groq_api(prompt, req.api_key, req.temperature)
        else:
            output_data = generate_local_linguistic_ai(word)
            model_name = "LexiGen Built-In AI Engine"
    except Exception as e:
        output_data = generate_local_linguistic_ai(word)
        model_name = f"Local Fallback Engine ({str(e)[:50]}...)"

    latency_ms = int((time.time() - start_time) * 1000)

    return {
        "success": True,
        "word": word,
        "model_used": model_name,
        "technique_applied": req.technique,
        "latency_ms": latency_ms,
        "prompt_executed": prompt,
        "resource_card": output_data
    }

WORKSPACE_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(os.path.join(WORKSPACE_DIR, "index.html")):
    app.mount("/", StaticFiles(directory=WORKSPACE_DIR, html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    print("Starting LexiGen AI Live Server on http://localhost:8000...")
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)
