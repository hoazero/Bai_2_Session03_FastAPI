from fastapi import FastAPI

app = FastAPI()

books = [
    {
    "id": 1,
    "title": "Python Basic",
    "author": "Nguyen Van A",
    "category": "programming",
    "year": 2022,
    "is_available": True
    },
    {
    "id": 2,
    "title": "Web API Design",
    "author": "Tran Van B",
    "category": "web",
    "year": 2021,
    "is_available": False
    }
]

@app.get("/books/available")
def get_available():
    available_book = []
    for i in books:
        if i["is_available"] == True:
            available_book.append(i)

    if not available_book:
        return {
            "message": "not found"
        }
    else:
        return {
            "available_book": available_book
        }
    
@app.get("/books/borrowed")
def get_available():
    borrowed_book = []
    for i in books:
        if i["is_available"] == False:
            borrowed_book.append(i)

    if not borrowed_book:
        return {
            "message": "not found"
        }
    else:
        return {
            "available_book": borrowed_book
        }