from flask import Flask, jsonify, request


# create a Flask app instance
app = Flask(__name__)



from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
db = SQLAlchemy(app)



##NOTE -> your schema (table shape) declare it once so DB knowns what columns exist and rules to enfore 
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)   # DB hands out the numbers, needs to be an int 
    name = db.Column(db.String(80), nullable=False) # needs to be a string 80 charc max
    email = db.Column(db.String(120), unique=True, nullable=False) # email needed, 120 char max and must be unique 

    
    # returns a dictionary 
    def to_dict(self):
        return {"user_id": self.id, "name": self.name, "email": self.email}




#NOTE - this is a route to get user 
# <int:user_id> -> is a route parameter, which means that the value of user_id will be passed to the function as an argument. Flask grabs whatever is in this 
# slot "converts it into an int and hands it to your function" 
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = db.session.get(User, user_id)
    if user is None:
        return jsonify({"error": "user not found"}), 404
    return jsonify(user.to_dict()), 200




# Frontend: form takes name + email, sends them as JSON with the keys spelled exactly how the endpoint expects.
# Backend: checks they actually arrived and are valid, then saves.
#NOTE - this is a route to create a user
@app.route('/users', methods=['POST'])
def create_user():

    # holds the raw incoming HTTP request data 
    data = request.get_json()

    # edge case
    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "name and email required"}), 400

    # build a User object (one row) from the client's data; id not assigned yet
    user = User(name=data["name"], email=data["email"])

    # add to db
    db.session.add(user) # stage it -> we add name and email
    db.session.commit()  # id assigned right here

    
    # send the new user back as JSON, 201 = created
    return jsonify(user.to_dict()), 201




@app.route('/users', methods=['GET'])
def list_users():
    return jsonify([u.to_dict() for u in User.query.all()]), 200





@app.route('/')
def index():
    return render_template('index.html')




# if you run this file directly, run the Flask app
if __name__ == '__main__':
    app.run(debug=True)
