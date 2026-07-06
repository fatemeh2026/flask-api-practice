from flask import (request,
                   jsonify)
from  flask_jwt_extended import (jwt_required,
                                 get_jwt_identity)
from app.models import Note
from app import db
from app.notes import notes

@notes.route("/notes", methods=["POST"]) #Create
@jwt_required()
def create_note():
    user_id= get_jwt_identity()
    data= request.get_json()

    title= data.get("title")
    content= data.get("content")

    if not title or not content:
        return jsonify({"error":"title and content are required"}), 400
    
    note= Note(
        title=title,
        content=content,
        user_id= user_id
    )

    db.session.add(note)
    db.session.commit()

    return jsonify({"message":"Note created successfully"}), 201



@notes.route("/notes", methods=['GET']) #Get All
@jwt_required()
def get_notes():
    user_id= get_jwt_identity()

    notes= Note.query.filter_by(
        user_id=user_id
    ).all()

    
    
    result=[]
    
    for note in notes:

        result.append({
            "id":note.id,
            "title": note.title,
            "content": note.content
        })

    return jsonify(result), 200



@notes.route("/notes/<int:id>", methods=['GET']) # Get One
@jwt_required()
def get_one(id):
     user_id=get_jwt_identity()

     note= Note.query.filter_by(
         id=id,
         user_id=user_id
     ).first()

     if not note:
         return jsonify({"error":"note not found"}), 404
     
     return jsonify({
         "id": note.id,
         "title": note.title,
         "content":note.content
     }), 200


@notes.route("/notes/<int:id>", methods=['PUT']) #Update note
@jwt_required()
def update_note(id):

    user_id=get_jwt_identity()

    note= Note.query.filter_by(
        id=id,
        user_id=user_id
    ).first()

    if not note:
        return jsonify({"error": "Note  not found"})

    data= request.get_json()

    title=data.get("title")
    content=data.get("content")

    if not title or not content:
        return jsonify({"error":"title and content are required"}),400
    
    title=note.title
    content=note.content

    db.session.commit()
    return jsonify({"messsage":"note updated successfully"}), 200


@notes.route("/notes/<int:id>", methods=['PATCH'])
@jwt_required()
def patch_id(id):
    user_id= get_jwt_identity()

    note= Note.query.filter_by(
        id=id,
        user_id=user_id
    ).first()

    if not note:
        return jsonify({"error":"note not found"}), 404
    
    data= request.get_json()

    if "title" in data:
        note.title= data.get("title")

    if "content" in data:
        note.content= data.get("content")

    db.session.commit()

    return jsonify({"message": "Note updated successfully"}), 200



@notes.route("/notes/<int:id>", methods=['DELETE'])
@jwt_required()
def delete_note(id):
    user_id=get_jwt_identity()

    note= Note.query.filter_by(
        id=id,
        user_id=user_id
    ).first()

    if not note:
        return jsonify({"error":"Note not found"}), 404
    
    db.session.delete(note)
    db.session.commit()

    return jsonify({"message":"Note deleted successfully"}), 200
    
