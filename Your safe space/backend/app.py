from flask import Flask, jsonify, request
from flask_cors import CORS
from db import users_collection, mood_collection

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})


# ---------------- TEST ----------------
@app.route('/')
def home():
    return jsonify({"message": "Backend running"})


# ---------------- SAVE USER ----------------
@app.route('/api/save-user', methods=['POST'])
def save_user():
    data = request.get_json()

    user = {
        "uid": data["uid"],
        "email": data["email"]
    }

    users_collection.insert_one(user)
    return {"message": "User saved"}


# ---------------- ADD MOOD ----------------
@app.route('/api/add-mood', methods=['POST'])
def add_mood():
    data = request.get_json()

    mood_data = {
        "mood": data["mood"],
        "email": data["email"]
    }

    mood_collection.insert_one(mood_data)

    return {"message": "Mood saved"}


# ---------------- GET MOODS ----------------
@app.route('/api/get-moods/<email>', methods=['GET'])
def get_moods(email):

    moods = list(mood_collection.find({"email": email}, {"_id": 0}))

    return jsonify(moods)

# ---------------- ADD JOURNAL ----------------
from db import journal_collection

@app.route('/api/add-journal', methods=['POST'])
def add_journal():
    data = request.get_json()

    journal_data = {
        "email": data["email"],
        "text": data["text"]
    }

    journal_collection.insert_one(journal_data)

    return {"message": "Journal saved"}


# ---------------- GET JOURNAL ----------------
@app.route('/api/get-journal/<email>', methods=['GET'])
def get_journal(email):

    entries = list(journal_collection.find({"email": email}, {"_id": 0}))

    return jsonify(entries)


if __name__ == '__main__':
    app.run(debug=True)