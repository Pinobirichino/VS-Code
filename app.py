from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
    return render_template("Progetto_html.html")
if __name__ == "__main__":
    app.run(debug=True)

@app.route("/")
def home():
    return "<h1Homepage</h1>"

@app.route("/Sport")
def Sport():
    return "<h1>Jacopo</h1><p>MI chiamo Jacopo</p>"

@app.route("/Trova-il-mio-sport")
def Trova_il_mio_sport():
    return "<h1>Progetti</h1><ul><li>Sito personale</li><li>Quiz</li></ul>"

@app.route("/Scopo-del-progetto")
def Scopo_del_progetto():
    return "<h1>Scopo del progetto</h1>"

@app.route("/Fonti")
def Fonti():
    return "<h1> Fonti</h1>"