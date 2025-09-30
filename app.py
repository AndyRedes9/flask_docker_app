from flask import Flask, render_template
from datetime import datetime
import os, platform, getpass

app = Flask(__name__)

@app.route("/")
def home():
    ahora = datetime.now()
    datos = {
        "fecha": ahora.strftime("%d-%m-%Y"),
        "hora": ahora.strftime("%H:%M:%S"),
        "so": f"{platform.system()} {platform.release()}",
        "usuario": getpass.getuser(),
        "home": os.path.expanduser("~"),
        "cwd": os.getcwd(),
    }
    return render_template("index.html", **datos)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
