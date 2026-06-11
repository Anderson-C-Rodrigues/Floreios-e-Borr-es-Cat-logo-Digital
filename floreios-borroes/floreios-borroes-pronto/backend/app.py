from flask import Flask, jsonify
from flask_cors import CORS

from routes.admin import admin_bp
from routes.categorias import categorias_bp
from routes.livros import livros_bp
from routes.usuarios import usuarios_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(livros_bp)
app.register_blueprint(categorias_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(admin_bp)


@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({
        "status": "online",
        "projeto": "Floreios & Borrões",
        "mensagem": "Backend Flask funcionando."
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
