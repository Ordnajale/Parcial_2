from typing import Any, Dict, List, Tuple, Optional
from flask import request
from contextlib import contextmanager
from db.db import SessionLocal # <-- Importando la sesión
from db.Models import Tabla1


@contextmanager
def get_db():
    db = SessionLocal() # <-- Usa la consulta con la sesión importada
    try: 
        yield db # <-- Mantiene la sesión
    finally:
        db.close() # <-- La cierra
        
def get() -> Tuple[list[Tabla1], Any]:
    ## Iniciar sesión con la base de datos
    with get_db() as db:
        products = db.query(Tabla1).all()
        return products, None

def create(data: Dict[str,Any]) -> Tuple[Optional[Tabla1], Any]:
    ## Iniciar sesión con la base de datos
    with get_db() as db:
        products = Tabla1(name = data['name'],generic_id = data['generic_id'], laboratory_id = data['laboratory_id'],pharmaceutical_form_id = data['pharmaceutical_form_id'])
        db.add(products)
        db.commit()
        db.refresh(products)
        return products, None
    
def delete(id:int) -> Tuple[bool[Tabla1], Any]: # <--
    
    ## Iniciar sesión con la base de datos
    
        with get_db() as db:

            product = db.query(Tabla1).filter(Tabla1.id == id).first()

            if not product:
                return False, {"id": "Tabla1 not found"}

            db.delete(product)
            db.commit()

        return True, None
    

    
def update(id:int, data: Dict[str,Any]) -> Tuple[Optional[Tabla1], Any]: # <--
    ## Iniciar sesión con la base de datos
    with get_db() as db:
        products = db.query(Tabla1).filter(Tabla1.id == id).first() # <-- Confirma la existencia del registro en la base de datos
        if not products:
            return False, {"id": "products not found"}
        
        products.name = (data.get("name") or "").strip()
        products.generic_id = (data.get("generic_id") or "").strip()
        products.laboratory_id = (data.get("laboratory_id") or "").strip()
        products.pharmaceutical_form_id = (data.get("pharmaceutical_form_id") or "").strip()
        db.commit()
        db.refresh(products)
        return products, None