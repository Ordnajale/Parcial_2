#Imports de estructura 
import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
from flask_jwt_extended import JWTManager

##Indicando las rulas de acceso a Routes
from routes.tabla_1.routes import laboratories_bp
from routes.tabla_2.routes import laboratories_bp
from routes.tabla_3.routes import laboratories_bp

from datetime import timedelta

def run_app():
    load_dotenv()
    app = Flask(__name__)
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=int(os.getenv("JWT_EXPIRES_MIN")))
    jwt = JWTManager(app)
    CORS(
        app,
        resources= {r"/*":{"origins": "*"}},
        supports_credentials=False,
        expose_headers=["Authorization"],
        allow_headers=["content-type", "Authorization"],
        methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"]
    )
    
    ### Regitrar rutas creadas en routes
    app.register_blueprint(laboratories_bp, url_prefix="/Laboratories")
    app.register_blueprint(laboratories_bp, url_prefix="/Laboratories")
    app.register_blueprint(laboratories_bp, url_prefix="/Laboratories")
    return app

app = run_app()

if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST","127.0.0.1"),
        port=int(os.getenv("PORT", 5000)),
        debug=True
    )