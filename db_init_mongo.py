import os
from dotenv import load_dotenv
from db.mongo import get_mongo_db


load_dotenv()
PRODUCTS_COLLECTION= str(os.getenv("MONGO_COLLECTION_1"))
PATOLOGIES_COLLECTION= str(os.getenv("MONGO_COLLECTION_2"))

def init_mongo():
    db = get_mongo_db()
    validator_1 = {

        "$jsonSchema": {

            "bsonType": "object",

            "required": [

                "product_id",

                "name",

                "image_url",

                "image_type",

                "created_at",

                "updated_at"

            ],

            "properties": {

                "_id": {

                    "bsonType": "objectId"

                },

                "product_id": {

                    "bsonType": "int",

                    "minimum": 1

                },

                "name": {

                    "bsonType": "string",

                    "minLength": 2

                },

                "image_url": {

                    "bsonType": "string",

                    "pattern": "^https?://"

                },

                "image_type": {

                    "enum": [

                        "frontal",

                        "lateral",

                        "etiqueta",

                        "ingredientes",

                        "otra"

                    ]

                },

                "created_at": {

                    "bsonType": "date"

                },

                "updated_at": {

                    "bsonType": "date"

                }

            },

            "additionalProperties": False

        }

    }
    validator_2 = {

        "$jsonSchema": {

            "bsonType": "object",

            "required": [

                "product_id",

                "name",

                "image_url",

                "image_type",

                "created_at",

                "updated_at"

            ],

            "properties": {

                "_id": {

                    "bsonType": "objectId"

                },

                "patologie_id": {

                    "bsonType": "int",

                    "minimum": 1

                },

                "name": {

                    "bsonType": "string",

                    "minLength": 2

                },

                "image_url": {

                    "bsonType": "string",

                    "pattern": "^https?://"

                },

                "image_type": {

                    "enum": [

                        "frontal",

                        "lateral",

                        "etiqueta",

                        "ingredientes",

                        "otra"

                    ]

                },

                "created_at": {

                    "bsonType": "date"

                },

                "updated_at": {

                    "bsonType": "date"

                }

            },

            "additionalProperties": False

        }

    }
    collections = db.list_collection_names()
    if PRODUCTS_COLLECTION not in collections:
        db.create_collection(PRODUCTS_COLLECTION, validator = validator_1)
        
    if PATOLOGIES_COLLECTION not in collections:
        db.create_collection(PATOLOGIES_COLLECTION, validator = validator_1)
        


if __name__ == "__main__":
    init_mongo()