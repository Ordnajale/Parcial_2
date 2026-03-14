from common.HTTP import ok, bad_request, created
#Carga el service
from routes.tabla_2 import service # <-- importando el service para ejecutar logica de negocio

### Se carga el service

def get():
    data, error = service.get() #<-- pasa la data
    if error:
        return bad_request(message="No se pudo obtener las productos", errors=error)
    return ok(data=[d.to_dict() for d in data], message="productos obtenidas con éxito")

def create(data):
    result, error = service.create(data) #<-- pasa la data
    if error:
        return bad_request(message="Error creando las productos", errors=error)

    return created(data=result.to_dict(), message="productos creadas con éxito")

def delete(id:int): # <-- se parametriza el id como  argumento desde el body de postman
    result, error = service.delete(id) # <-- Pasa el ID
    if error:
        return bad_request(message="Error deleting products", errors=error)
    return ok(data=result, message="products with id: " + str(id) + " Deleted succesfully")

def update(id:int, data): # <-- se parametriza el id como  argumento desde el body de postman
    result, error = service.update(id, data) # <-- Pasa el ID
    if error:
        return bad_request(message="Error updating products", errors=error)

    return ok(data=result.to_dict(), message="products with id: " + str(id) + " Updated succesfully") 