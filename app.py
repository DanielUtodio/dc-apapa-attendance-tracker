from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from datetime import datetime
from zoneinfo import ZoneInfo


client = MongoClient("mongodb://localhost:27017/")
db = client["church_attendance"]
members_collection = db["members"]
attendance_collection = db["attendance"]

app = Flask(__name__)





@app.route("/")
def index():
    members = list(members_collection.find())

    return render_template(
        "dashboard/index.html",
        members=members
    )
@app.route("/dash")
def dash():
    return render_template("dashboard/dash.html")

@app.route("/create_member", methods=['POST'])
def create_member():
    data = request.get_json()
    current_time = datetime.now(ZoneInfo("Africa/Lagos"))
    full_name = data.get("fullName")
    phone = data.get("phone")
    address = data.get("address")
    gender = data.get("gender")
    marital_status = data.get("maritalStatus")
    initials = "".join(word[0].upper() for word in full_name.split())
    
    new_member = {
        "name": full_name,
        "initials": initials,
        "phone": phone,
        "address": address,
        "gender": gender,
        "marital_status": marital_status,
    }

    result = members_collection.insert_one(new_member)
    attendance_collection.insert_one({
    "member_id": result.inserted_id,
    "date": current_time.strftime("%Y-%m-%d"),
    "time_in": current_time.strftime("%I:%M:%S %p"),
    "is_present": True
})
    
    existing = members_collection.find_one({
    "phone": phone
})

    if existing:
        return jsonify({
        "status":"error",
        "message":"Member already exists."
    }),400

    new_member["_id"] = str(result.inserted_id)    
    return jsonify({"status": "success", "message": "Member added successfully", "data": new_member}), 201

if __name__ == "__main__":
    app.run(debug=True)

