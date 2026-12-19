from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, Path

app = FastAPI(
    version="0.0.1"
)
categories = []


@app.get("/categories", tags=["Получить список категорий"])
def get_categories():
    return categories


class BaseCategory(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)


@app.post("/categories", status_code=201, tags=["Создать категорию"])
def add_categories(add_category: BaseCategory):
    data = {
        "id": str(uuid4()),
        "name": add_category.name
    }
    categories.append(data)
    return f"✅ Категория '{add_category.name}' добавлена!"


class CategoryUpdate(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)


@app.patch("/categories/{category_id}", tags=["Изменить категорию"])
def update_category(
        category_update: CategoryUpdate,
        category_id: str = Path(...)):
    for category in categories:
        if category["id"] == category_id:
            category["name"] = category_update.name
            return categories
    raise HTTPException(status_code=404, detail='Книга не найдена')


@app.delete("/categories/{category_id}", tags=["Удалить категорию"])
def delete_category(category_id: str = Path(...)):
    for category in categories:
        if category["id"] == category_id:
            categories.remove(category)
            return f"Категория '{category["name"]}' удалена"
    raise HTTPException(status_code=404, detail='Категория не найдена')
