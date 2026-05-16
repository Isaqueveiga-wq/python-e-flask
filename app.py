from flask import Flask, render_template, request

app = Flask(__name__)

@app.get("/")
def formulario():
    return render_template("form.html")

@app.post("/enviar")
def enviar():
    nome = request.form.get("nome")   # pega do input name="nome"
    idade = request.form.get("idade") # pega do input name="idade"

    # aqui são variáveis normais do Python
    # você pode validar, converter, salvar em banco etc.
    return render_template("sucesso.html", nome=nome, idade=idade)

if __name__ == "__main__":
    app.run(debug=True)