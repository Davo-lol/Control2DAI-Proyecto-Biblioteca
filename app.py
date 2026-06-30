from flask import Flask, jsonify, request

app = Flask(__name__)

#Repositorio espera de datos #
#Esto no representa persistencia de datos 
libros = {
    101: {
        "id":101,"tirulo":"Clean code","autor":"Robert C. Martin", "Disponible":True},
    102: {
        "id":102,"tirulo":"Python Crash C","autor":"Erick Matthes", "Disponible":True },
    103: {
        "id":101,"tirulo":"Architecture Patterns","autor":"GoF", "Disponible":False}
    }

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje":"API REST  de Biblioteca Universitaria",
            "version":"1.0",
            "endpoints":[
                "GET /libros",#Muestra todos los libros 
                "GET /libros/<id>", # INformacion de UN libro
                "POST /libros", #Crear un nuevo libro
                "PUT / libros/<id>" #Modificar laBorrar un libro 
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)