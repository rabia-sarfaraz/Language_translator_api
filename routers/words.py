from fastapi import APIRouter

router = APIRouter(prefix="/words", tags=["Words"])

# Dummy data (you can later connect with database)
WORDS = {
    "english": [
        {"word": "Hello", "meaning": "A greeting", "example": "Hello, how are you?"},
        {"word": "Book", "meaning": "A set of written pages", "example": "I read a book."}
    ],
    "french": [
        {"word": "Bonjour", "meaning": "Good morning / Hello", "example": "Bonjour, comment ça va?"},
        {"word": "Merci", "meaning": "Thank you", "example": "Merci beaucoup!"}
    ]
}

@router.get("/{language}")
def get_words(language: str):
    data = WORDS.get(language.lower())
    if not data:
        return {"error": "Language not found"}
    return {"language": language, "words": data}
