from flask import Flask, request, jsonify, render_template
import pickle

app = Flask(__name__)

# Load your trained model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/detect", methods=["POST"])
def detect():
    followers = int(request.form["followers"])
    following = int(request.form["following"])
    posts = int(request.form["posts"])
    verified = int(request.form["verified"])

    prediction = model.predict([[followers, following, posts, verified]])
    if prediction[0] == 1:
        result = "Fake Profile ⚠️"
    else:
        result = "Real Profile ✅"

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)