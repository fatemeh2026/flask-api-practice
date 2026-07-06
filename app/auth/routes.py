from flask import(request, jsonify)
from flask_jwt_extended import ( create_access_token,
                                jwt_required,
                                get_jwt_identity)
from werkzeug.security import(check_password_hash,
                              generate_password_hash)
from app.models import User
from app.auth import auth
from app import db

@auth.route("/register", methods=['POST'])
def register():
    data=request.get_json()

    username= data.get("username")
    email= data.get("email")
    password=data.get("password")

    if not username or not email or not password:
        return jsonify({"error":"all filed are required"}), 400
    
    if User.query.filter_by(username=username).first():
        return jsonify({"error": "username already exsits"}), 409
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "email already exsits"}), 409
    
    hash_password= generate_password_hash(password)

    user= User(
        username=username,
        email=email,
        password=hash_password
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message":"reister successfully"}), 201


@auth.route("/login", methods=["POST"])
def login():

    data= request.get_json()

    username= data.get("username")
    password= data.get("password")

    if not username   or not password:
        return jsonify({"error":" username and password are required"})
    
    user=User.query.filter_by(username=username).first()
    if not user:
        return jsonify({"error":"Invalid username or password"}), 401
    if not check_password_hash(user.password,password):
        return jsonify({"error":"Invalid username or password"}), 401
    
    access_token= create_access_token(identity=str(user.id))

    return jsonify({"message":"login successfuly", "access_token": access_token}), 200


@auth.route("/profile",methods=["GET"])
@jwt_required()
def profile():
     user_id=get_jwt_identity()

     user=db.session.get(User, user_id)
     return jsonify({
         "id":user.id,
         "username": user.username,
         "email":user.email
     }), 200