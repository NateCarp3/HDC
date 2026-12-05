from flask import Flask, render_template

# Images live in templates/img so the same folder works on Render (static site) and locally.
app = Flask(__name__, static_folder="templates/img", static_url_path="/img")


@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
