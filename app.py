from flask import Flask, render_template
app=Flask(__name__)

@app.route("/")
def home():
    return render_template("Progetto_html.html")


@app.route("/Sport")
def Sport():
    return render_template("Sport.html")


@app.route("/Trova-il-mio-sport")
def Trova_il_mio_sport():
    return render_template("Trovailtuosport.html")


@app.route("/Scopo-del-progetto")
def Scopo_del_progetto():
    return render_template("Scopodelprogetto.html")

if __name__ == "__main__":
    app.run(debug=True)
