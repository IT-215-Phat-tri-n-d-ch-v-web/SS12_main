from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db, Base, engine
from sqlalchemy import text
from model import UserModel
from schemas import UserRequestDTO
# from user_services import 
import user_services

app = FastAPI(
    title= "Manager Users"
)

Base.metadata.create_all(bind= engine)

@app.get("/test-connections")
def test_connections(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "Kết nối thành công"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Không thể kết nối{str(e)}")
    

#API Thêm user 
@app.post("/users", tags=["Users"], status_code=status.HTTP_201_CREATED)
def add_users(user: UserRequestDTO ,db: Session = Depends(get_db)):
    db_user = user_services.create_user(db, user)
    if not db_user:
        raise HTTPException(status_code=404, detail="Thêm dữ liệu không thành công")
    return {
        "status_code": 201,
        "message": "Thêm thành công",
        "data": db_user
    }

#API lấy user
@app.get("/users/{user_id}", tags=["Users"])
def get_user(user_id: int,db:Session = Depends(get_db)):
    db_user = user_services.get_user(db,user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="ID not found")
    return{
        "status_code": 200,
        "message": "Lấy dữ liệu thành công",
        "data": db_user
    }

#API Cập nhật user
@app.put("/users/{user_id}")
def update_user(user_id: int, user: UserRequestDTO,db:Session = Depends(get_db)):
    db_user = user_services.update_user(db, user_id, user)
    if not db_user:
        raise HTTPException(status_code=404, detail="Cập nhật thất bại")
    return{
        "status_code": 200,
        "message": "Cập nhật thành công dữ liệu thành công",
        "data": db_user
    }


# API xóa user
@app.delete("/users/{user_id}", tags=["Users"])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_services.delete_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Xóa thất bại")
    return {
        "status_code": 200,
        "message": "Xóa thành công",
        "data": db_user
    }