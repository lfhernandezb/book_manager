from typing import List, Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas, auth, crud, models

router = APIRouter(prefix="/books", tags=["books"])

@router.get("/", response_model=List[schemas.BookResponse])
def read_books(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user: Annotated[models.User, Depends(auth.get_current_user)] = None # Require auth for all
):
    return crud.get_books(db, skip=skip, limit=limit)

@router.get("/{book_id}", response_model=schemas.BookResponse)
def read_book(
    book_id: int, 
    db: Session = Depends(get_db),
    current_user: Annotated[models.User, Depends(auth.get_current_user)] = None
):
    db_book = crud.get_book(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.post("/", response_model=schemas.BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(
    book: schemas.BookCreate, 
    db: Session = Depends(get_db),
    admin_user: Annotated[models.User, Depends(auth.get_admin_user)] = None
):
    return crud.create_book(db=db, book=book)

@router.put("/{book_id}", response_model=schemas.BookResponse)
def update_book(
    book_id: int, 
    book: schemas.BookUpdate, 
    db: Session = Depends(get_db),
    admin_user: Annotated[models.User, Depends(auth.get_admin_user)] = None
):
    db_book = crud.update_book(db, book_id=book_id, book=book)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.delete("/{book_id}")
def delete_book(
    book_id: int, 
    db: Session = Depends(get_db),
    admin_user: Annotated[models.User, Depends(auth.get_admin_user)] = None
):
    success = crud.delete_book(db, book_id=book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}
