from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Campus Maintenance Reporter - Team 14</h1><p>Website is working!</p>"

if __name__ == "__main__":
    app.run(debug=True)
    