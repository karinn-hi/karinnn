from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)
classifier = pipeline("sentiment-analysis")  # Puedes cambiar el pipeline según tu modelo

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/comunicar", methods=["POST"])
def comunicar():
    texto = request.form.get("mensaje")
    resultado = classifier(texto)
    return jsonify(resultado)

if __name__ == "__main__":
    app.run(debug=True)
