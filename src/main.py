from typing import Annotated, List, Literal

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

word_fake_db = [
    {"english": "apple", "russian": "яблоко"},
    {"english": "banana", "russian": "банан"},
    {"english": "computer", "russian": "компьютер"},
    {"english": "developer", "russian": "разработчик"},
    {"english": "environment", "russian": "окружение"},
    {"english": "function", "russian": "функция"},
    {"english": "grape", "russian": "виноград"},
    {"english": "happiness", "russian": "счастье"},
    {"english": "interface", "russian": "интерфейс"},
    {"english": "journey", "russian": "путешествие"},
    {"english": "knowledge", "russian": "знание"},
    {"english": "library", "russian": "библиотека"},
    {"english": "mountain", "russian": "гора"},
    {"english": "notebook", "russian": "тетрадь"},
    {"english": "opportunity", "russian": "возможность"},
    {"english": "programming", "russian": "программирование"},
    {"english": "queue", "russian": "очередь"},
    {"english": "resolution", "russian": "разрешение"},
    {"english": "software", "russian": "программное обеспечение"},
    {"english": "table", "russian": "стол"},
    {"english": "umbrella", "russian": "зонт"},
    {"english": "variable", "russian": "переменная"},
    {"english": "weather", "russian": "погода"},
    {"english": "xylophone", "russian": "ксилофон"},
    {"english": "yesterday", "russian": "вчера"},
    {"english": "zenith", "russian": "зенит"},
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/search")
async def search_word(
    word: Annotated[str, Query()],
    lang: Annotated[Literal["english", "russian"], Query()] = "english",
):
    word = word.lower()
    results = [w for w in word_fake_db if word in w[lang].lower()]
    return results


@app.get("/recent")
async def get_recent_uploaded_words():
    recent = word_fake_db[-5:]
    return recent


@app.post("/")
async def add_new_word(
    english: Annotated[str, Query()], russian: Annotated[str, Query()]
):
    new_record = {"english": english.lower(), "russian": russian.lower()}
    word_fake_db.append(new_record)
    return new_record
