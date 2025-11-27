from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Virtuelle enheder
devices = {
    "stue_lampe": False,
    "bevaegelses_sensor": False,
    "temperatur_sensor": 22
}


@app.route("/")
def index():
    return render_template("index.html", devices=devices)


@app.route("/toggle/<device>")
def toggle(device):
    if device in devices and isinstance(devices[device], bool):
        devices[device] = not devices[device]
    return redirect(url_for('index'))


@app.route("/set_temp", methods=["POST"])
def set_temp():
    devices["temperatur_sensor"] = int(request.form["temperature"])
    return redirect(url_for('index'))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
