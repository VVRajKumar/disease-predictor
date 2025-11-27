from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from flask_bcrypt import Bcrypt

app = Flask(__name__)
CORS(app)
bcrypt = Bcrypt(app)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["hospital_db"]
users_collection = db["users"]

# Register Endpoint
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if users_collection.find_one({"username": username}):
        return jsonify({"error": "Username already exists!"}), 400

    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
    users_collection.insert_one({"username": username, "password": hashed_password})
    return jsonify({"message": "User registered successfully!"}), 201

# Login Endpoint
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    user = users_collection.find_one({"username": username})
    if user and bcrypt.check_password_hash(user["password"], password):
        return jsonify({"message": "Login successful!"}), 200
    return jsonify({"error": "Invalid username or password!"}), 401

# Diagnose Endpoint
@app.route('/diagnose', methods=['POST'])
def diagnose():
    data = request.get_json()
    symptoms = data.get("symptoms", [])

    if not symptoms:
        return jsonify({"error": "No symptoms provided."}), 400

    # Example diagnosis logic
    if set(["fever", "cough"]).issubset(symptoms):
        return jsonify({"disease": "Flu", "cure": "Rest, drink fluids, and take paracetamol."})
    return jsonify({"disease": "Unknown", "cure": "Consult a doctor for further diagnosis."})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
