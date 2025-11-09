from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import SessionLocal, engine

# Создаём таблицы
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Glossary API")

# Dependency — создаём сессию БД
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/terms", response_model=list[schemas.TermOut])
def read_terms(db: Session = Depends(get_db)):
    return crud.get_terms(db)


@app.get("/terms/{keyword}", response_model=schemas.TermOut)
def read_term(keyword: str, db: Session = Depends(get_db)):
    db_term = crud.get_term_by_keyword(db, keyword)
    if not db_term:
        raise HTTPException(status_code=404, detail="Term not found")
    return db_term


@app.post("/terms", response_model=schemas.TermOut)
def create_term(term: schemas.TermCreate, db: Session = Depends(get_db)):
    existing = crud.get_term_by_keyword(db, term.keyword)
    if existing:
        raise HTTPException(status_code=400, detail="Term already exists")
    return crud.create_term(db, term)


@app.put("/terms/{keyword}", response_model=schemas.TermOut)
def update_term(keyword: str, term_update: schemas.TermUpdate, db: Session = Depends(get_db)):
    db_term = crud.update_term(db, keyword, term_update)
    if not db_term:
        raise HTTPException(status_code=404, detail="Term not found")
    return db_term


@app.delete("/terms/{keyword}")
def delete_term(keyword: str, db: Session = Depends(get_db)):
    db_term = crud.delete_term(db, keyword)
    if not db_term:
        raise HTTPException(status_code=404, detail="Term not found")
    return {"message": f"Term '{keyword}' deleted successfully"}