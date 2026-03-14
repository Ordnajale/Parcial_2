from flask import Blueprint, request
from routes.tabla_1 import controller #<-- Importando el controller para la ruta getALL 
from flask_jwt_extended import jwt_required
products_bp = Blueprint("products_bp", __name__)

# solo en caso de necesitar restricciones por JWT y Token
'''
@products_bp.before_request
@jwt_required()
def before_request():
    pass
'''
@products_bp.route("/get", methods=["GET"]) #Toda ruta debe proseguir con una función
def get():
    return controller.get() # <-- redirecciona la consulta

@products_bp.route("/create", methods=["POST"]) #Toda ruta debe proseguir con una función
def create():
    return controller.create(request.get_json() or {}) # <-- redirecciona la consulta

@products_bp.route("/delete/<int:id>", methods = ["DELETE"]) # <-- <> El PAD nos permite predefinir un parametro, en este caso se necesita identificar el registro a borrar, de manera que se interna el id, que funciona como primary key
def delete(id):
    return controller.delete(id)

@products_bp.route("/update/<int:id>", methods = ["PUT"]) # <-- <> El PAD nos permite predefinir un parametro, en este caso se necesita identificar el registro a borrar, de manera que se interna el id, que funciona como primary key
def update(id):
    return controller.update(id, request.get_json() or {})