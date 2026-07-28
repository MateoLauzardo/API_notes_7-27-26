from flask import Flask, jsonify, request


# create a Flask app instance
app = Flask(__name__)





#NOTE - this is a route to get user 
# <int:user_id> -> is a route parameter, which means that the value of user_id will be passed to the function as an argument
@app.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user_data = {
        "user_id": user_id,
        "name": "John Doe",
        "email": "john.doe@example.com"
    }
    
    return jsonify(user_data), 200



# Frontend: form takes name + email, sends them as JSON with the keys spelled exactly how the endpoint expects.
# Backend: checks they actually arrived and are valid, then saves.
#NOTE - this is a route to create a user
@app.route('/create_user', methods=['POST'])
def create_user():
    # Get the JSON data from the request
    data = request.get_json()

    # Create a new user with the provided data
    user_data = {
        "user_id": 1,
        # the "name" and "email" keys must match the keys in the JSON data sent from the frontend
        # data.get("full_name")   # backend asks for this
        # JSON.stringify({ full_name: "Ana" })   // frontend must send this
        "name": data.get("name", "Unknown"),
        "email": data.get("email", "unknown@example.com")
    }

    return jsonify(user_data), 201




# if you run this file directly, run the Flask app
if __name__ == '__main__':
    app.run(debug=True)