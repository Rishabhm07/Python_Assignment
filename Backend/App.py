from flask import Flask, jsonify, request
from dotenv import load_dotenv
import json
import os
import pymongo
#to load environment variables from a .env file into the application.
load_dotenv()

MONGO_URL = os.getenv('MONGO_URL')

client = pymongo.MongoClient(MONGO_URL)
db = client.test
collection = db['flask-tutorial']

app = Flask(__name__)


@app.route('/api')
def api():
    with open('Backend/data.json', 'r') as file:
        data = json.load(file)

    return jsonify(data)


@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.json)
    collection.insert_one(form_data)
    return "Form submitted successfully"


@app.route('/view')
def view():
    data = list(collection.find())

    for item in data:
        del item['_id']

    return jsonify({'data': data})

@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    data = request.get_json()

    item_name = data.get('itemName')
    item_desc = data.get('itemDescription')

    todo = {
        "itemName": item_name,
        "itemDescription": item_desc
    }

    collection.insert_one(todo)

    return {"message": "To-Do item saved successfully"}


if __name__ == '__main__':
    app.run(host='localhost', port=9000, debug=True)
