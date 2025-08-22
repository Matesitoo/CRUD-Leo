from fastapi import FastAPI
from fastapi import Depends
from pydantic import BaseModel
import sqlite3

app = FastAPI()
"""
@app.get("/")
def raiz():
    return {"mensaje":"Bienvenido"}

@app.get("/informacion")
def infoMia():
    return {"Nombre":"Mateo","Apellido":"Torps", "Edad": 17, "Color fav:":"Verde"}

@app.get("/pantalon/{color}")
def pantalon(color:str):
    return {"Tu pantalon es de color": f"{color}"}

#una lista de algo
estudiantes = ["Tomas", "Axel", "Neri", "Micaela", "Alejandro", "Gadiel", "Juan", "Maria", "Lucas"]

@app.get("/estudiantes")
def getEstudiantes(limite: int = 0, orden: str = ""):
    if limite > 0 and orden == "alfabetico":
        res=[]
        for estudiante in range(limite):
            res.append(estudiantes[estudiante])
        
        res.sort()
        return {"estudiantes con limite": res}
    
    else:
        return {"estudiantes":estudiantes}

Coches = ["Cadillac, Toyota, Chrysler, Pagani, Chevrolet, volkswagen, Ford, Mitsubishi, Renault, Fiat,"]

def get_Marcas(limite: int = 0, orden: str = ""):
    if limite > 0 and orden == "alfabetico":

        dat = []

        for marcas in range(limite):
            dat.append(Coches[marcas])

        dat.sort
        return {"Marcas con limite": dat}
    else:
        return {"Marcas":Coches}
"""
class Cars(BaseModel):
    name: str
    motor: str
    owner: str

def connect():
    connection = sqlite3.connect("list.db")
    connection.row_factory = sqlite3.Row
    try:
        yield connection
    finally:
        connection.close()

def creacionTabla():
    connect = sqlite3.connect("list.db")
    connect.execute(
        "CREATE TABLE IF NOT EXISTS cars (id INTEGER PRIMARY KEY, nombre TEXT, motor TEXT, dueño TEXT)"
    )
    connect.commit()
    connect.close()

creacionTabla()

@app.get("/")
def raiz(db: sqlite3.Connection = Depends(connect)):
    res = db.execute("SELECT id, nombre, motor, dueño FROM cars").fetchall()
    return [dict(item) for item in res]


@app.post("/newCar")
def postCar(car: Cars, db: sqlite3.Connection = Depends(connect)):
    if car:
        db.execute(
            "INSERT INTO cars (nombre, motor, dueño) VALUES (?,?,?)",
            (car.name, car.motor, car.owner,)
        )
        db.commit()
        return {"msg": "Auto agregado"}
    else:
        return {"msg": "faltan datos"}

@app.put("/modifyCar/{id}")
def putCar(id: int, car: Cars, db: sqlite3.Connection = Depends(connect)):
    if car:
        db.execute(
            "UPDATE cars SET nombre = ?, motor = ?, dueño = ? WHERE id = ?",(car.name, car.motor, car.owner, id)
        )
        db.commit()
        return {"msg":"todo anashe"}
    else:
        return {"msg": "no funko"}

@app.delete("/deleteCar/{id}")
def deleteCar(id: int, db: sqlite3.Connection = Depends(connect)):
    db.execute("DELETE from cars WHERE id = ?",(id,))
    db.commit()
    return {"msg": "Auto eliminado"}