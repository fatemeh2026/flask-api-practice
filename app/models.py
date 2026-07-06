from app import db


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        nullable=False
    )
    email= db.Column(
        db.String(200),
        nullable=False
    )
    password= db.Column(
        db.String(229),
        nullable=False
    )

    notes = db.relationship(
        "Note",
        backref="user",
        lazy=False
    )


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(
        db.String(200),
        nullable=False
    )

    content = db.Column(
        db.Text,
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id")
    )