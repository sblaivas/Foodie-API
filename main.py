from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy #ORM

app = Flask(__name__)

#Create Database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///food.db"

db = SQLAlchemy(app)

class Restaurant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    restaurant = db.Column(db.String(50), nullable=False)
    food = db.Column(db.String(50), nullable=False)
    rating = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return{
            "id" : self.id,
            "restaurant" : self.restaurant,
            "food" : self.food,
            "rating" : self.rating
        }



#Create context manager to set file up
with app.app_context():
    db.create_all()

#Create Routes
@app.route("/")
def home():
    return jsonify({"message":"Welcome to the Foodie API!"})

#GET all restaurants
@app.route("/restaurants",methods=["GET"])
def get_restaurants():
    restaurants = Restaurant.query.all()

    return jsonify([restaurant.to_dict() for restaurant in restaurants])

#GET a specific restaurant
@app.route("/restaurants/<int:restaurant_id>", methods=["GET"])
def get_restaurant(restaurant_id):
    restaurant = Restaurant.query.get(restaurant_id)
    if restaurant:
        return jsonify([restaurant.to_dict()])
    else:
        return jsonify({"error":"restaurant not found"}), 404

#POST
@app.route("/restaurants",methods=["POST"])
def add_restaurant():
    data = request.get_json()

    new_restaurant = Restaurant(restaurant=data["restaurant"], 
                              food=data["food"],
                              rating=data['rating'])

    db.session.add(new_restaurant)
    db.session.commit()

    return jsonify([new_restaurant.to_dict()]), 201

#PUT 
@app.route("/restaurants/<int:restaurant_id>", methods=["PUT"])
def update_restaurant(restaurant_id):
    data = request.get_json()


    restaurant = Restaurant.query.get(restaurant_id)
    if restaurant:
        restaurant.restaurant = data.get("restaurant", restaurant.restaurant)
        restaurant.food = data.get("food", restaurant.food)
        restaurant.rating = data.get("rating", restaurant.rating)

        db.session.commit()
        return jsonify(restaurant.to_dict())
    else:
            return jsonify({"error":"restaurant not found"}), 404

#DELETE
@app.route("/restaurants/<int:restaurant_id>", methods=["DELETE"])
def delete_restaurant(restaurant_id):
    restaurant = Restaurant.query.get(restaurant_id)
    if restaurant:
        db.session.delete(restaurant)
        
        db.session.commit()
        return jsonify({"message":"restaurant was deleted!"})
    else:
        return jsonify({"error":"restaurant not found"}), 404








if __name__ == "__main__":
    app.run(debug=True)