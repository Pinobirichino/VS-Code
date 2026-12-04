from flask import Flask, render_template
app=Flask(__name__)

@app.route("/")
def home():
    return render_template("Progetto.html")

@app.route("/sport")
def sport():
    return render_template("Sport.html")


@app.route("/Trova_il_mio_sport")
def Trova_il_mio_sport():
    return render_template("Trova_il_mio_sport.html")


@app.route("/Scopo_del_progetto")
def Scopo_del_progetto():
    return render_template("Scopo_del_progetto.html")

if __name__ == "__main__":
    app.run(debug=True)
