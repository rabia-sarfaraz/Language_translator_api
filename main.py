from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Language Learning API", version="2.0")

# Allow Flutter frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Language Words (5 words each) ---
WORDS = {
    "english": [
        {"word": "Hello", "meaning": "A greeting", "example": "Hello, how are you?"},
        {"word": "Thank you", "meaning": "Gratitude", "example": "Thank you very much!"},
        {"word": "Goodbye", "meaning": "Farewell", "example": "Goodbye, see you soon!"},
        {"word": "Morning", "meaning": "Start of the day", "example": "Good morning, everyone!"},
        {"word": "Friend", "meaning": "A person you like", "example": "He is my best friend."},
    ],
    "french": [
        {"word": "Bonjour", "meaning": "Hello / Good Morning", "example": "Bonjour, comment ça va?"},
        {"word": "Merci", "meaning": "Thank you", "example": "Merci beaucoup!"},
        {"word": "Au revoir", "meaning": "Goodbye", "example": "Au revoir et bonne journée!"},
        {"word": "Ami", "meaning": "Friend", "example": "Il est mon meilleur ami."},
        {"word": "Nuit", "meaning": "Night", "example": "Bonne nuit!"},
    ],
    "urdu": [
        {"word": "ہیلو", "meaning": "Hello", "example": "ہیلو، آپ کیسے ہیں؟"},
        {"word": "شکریہ", "meaning": "Thank you", "example": "آپ کا بہت شکریہ!"},
        {"word": "الوداع", "meaning": "Goodbye", "example": "الوداع، پھر ملیں گے!"},
        {"word": "دوست", "meaning": "Friend", "example": "وہ میرا اچھا دوست ہے۔"},
        {"word": "صبح", "meaning": "Morning", "example": "صبح بخیر!"},
    ],
    "spanish": [
        {"word": "Hola", "meaning": "Hello", "example": "Hola, ¿cómo estás?"},
        {"word": "Gracias", "meaning": "Thank you", "example": "Muchas gracias!"},
        {"word": "Adiós", "meaning": "Goodbye", "example": "Adiós, nos vemos pronto!"},
        {"word": "Amigo", "meaning": "Friend", "example": "Él es mi mejor amigo."},
        {"word": "Noche", "meaning": "Night", "example": "Buenas noches!"},
    ],
}


class ChatRequest(BaseModel):
    language: str
    message: str


@app.get("/words/{language}")
async def get_words(language: str):
    lang = language.lower()
    if lang not in WORDS:
        raise HTTPException(status_code=404, detail="Language not found")
    return WORDS[lang]


@app.post("/chatbot/")
async def chatbot(request: ChatRequest):
    msg = request.message.lower()
    lang = request.language.lower()

    if lang == "english":
        if "hello" in msg:
            reply = "Hey there! How are you?"
        elif "thank" in msg:
            reply = "You're welcome!"
        elif "friend" in msg:
            reply = "A friend is someone who makes you smile."
        elif "bye" in msg:
            reply = "Goodbye! Have a nice day!"
        else:
            reply = "I'm still learning. Could you say that again?"

    elif lang == "french":
        if "bonjour" in msg:
            reply = "Salut! Comment ça va?"
        elif "merci" in msg:
            reply = "De rien! 😊"
        elif "ami" in msg:
            reply = "Un ami rend la vie belle."
        elif "nuit" in msg:
            reply = "Bonne nuit! 🌙"
        else:
            reply = "Je ne comprends pas, essayez encore!"

    elif lang == "urdu":
        if "ہیلو" in msg:
            reply = "ہیلو! آپ کیسے ہیں؟"
        elif "شکریہ" in msg:
            reply = "خوش رہیں! 😊"
        elif "دوست" in msg:
            reply = "دوست زندگی کا سب سے خوبصورت تحفہ ہے۔"
        elif "الوداع" in msg:
            reply = "خدا حافظ! جلد ملاقات ہوگی۔"
        else:
            reply = "مجھے سمجھ نہیں آیا، دوبارہ کوشش کریں۔"

    elif lang == "spanish":
        if "hola" in msg:
            reply = "¡Hola! ¿Cómo estás?"
        elif "gracias" in msg:
            reply = "¡De nada! 😊"
        elif "adiós" in msg:
            reply = "¡Hasta luego! Cuídate."
        elif "amigo" in msg:
            reply = "Un amigo es un tesoro. 💛"
        else:
            reply = "No entiendo eso. Intenta de nuevo."

    else:
        reply = "Language not supported yet."

    return {"reply": reply}
