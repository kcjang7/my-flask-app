from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hello Azure! v3 - 이거 되네 </h1>"

if __name__ == "__main__":
    app.run(debug=True)