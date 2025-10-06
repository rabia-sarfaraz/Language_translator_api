from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])

class ChatRequest(BaseModel):
    message: str
    language: str  # <-- selected language from app

# Dictionary-based translation (expandable easily)
TRANSLATIONS = {
    "french": {
        "good morning": "Bonjour",
        "hello": "Salut",
        "thank you": "Merci",
        "good night": "Bonne nuit",
        "how are you": "Comment ça va?",
        "book": "Livre",
        "apple": "Pomme"
    },
    "spanish": {
        "good morning": "Buenos días",
        "hello": "Hola",
        "thank you": "Gracias",
        "good night": "Buenas noches",
        "how are you": "¿Cómo estás?",
        "book": "Libro",
        "apple": "Manzana"
    },
    "urdu": {
        "good morning": "صبح بخیر",
        "hello": "ہیلو",
        "thank you": "شکریہ",
        "good night": "شب بخیر",
        "how are you": "آپ کیسے ہیں؟",
        "book": "کتاب",
        "apple": "سیب"
    }
}

@router.post("/")
def chat_response(request: ChatRequest):
    msg = request.message.lower().strip()
    lang = request.language.lower().strip()

    if lang not in TRANSLATIONS:
        return {"reply": "Sorry, that language is not supported yet."}

    # Find best match
    for key, val in TRANSLATIONS[lang].items():
        if key in msg:
            return {"reply": f"{val} ({key} in {lang.capitalize()})"}

    return {"reply": "Sorry, I don’t know that word yet 😅"}
