from flask import Flask, request, jsonify
from pymongo import MongoClient
from pymongo.write_concern import WriteConcern
from pymongo.read_preferences import ReadPreference

app = Flask(__name__)

MONGO_URI = "mongodb+srv://lab6_riyadass:hello123@lab6cluster.xzh17fw.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(MONGO_URI)
db = client["ev_db"]
collection = db["vehicles"]

@app.route("/insert-fast", methods=["POST"])
def insert_fast():
    data = request.json
    col = collection.with_options(write_concern=WriteConcern(w=1))
    result = col.insert_one(data)
    return {"id": str(result.inserted_id)}

@app.route("/insert-safe", methods=["POST"])
def insert_safe():
    data = request.json
    col = collection.with_options(write_concern=WriteConcern(w="majority"))
    result = col.insert_one(data)
    return {"id": str(result.inserted_id)}

@app.route("/count-tesla-primary")
def count_tesla():
    col = collection.with_options(read_preference=ReadPreference.PRIMARY)
    count = col.count_documents({"Make": "TESLA"})
    return {"count": count}

@app.route("/count-bmw-secondary")
def count_bmw():
    col = collection.with_options(read_preference=ReadPreference.SECONDARY_PREFERRED)
    count = col.count_documents({"Make": "BMW"})
    return {"count": count}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
