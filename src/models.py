from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    first_name: Mapped[str] = mapped_column(String(120), nullable=False)
    last_name: Mapped[str] = mapped_column(String(120), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)

    #relaciones
    #los follower van a ser una lista de la tabla Follower y su relación va a ser traeme
    #los datos de la lista follower a user 
    followers: Mapped[list["Follower"]] = relationship("Follower", foreign_keys="[Follower.user_to_id]", back_populates="followed")
    following: Mapped[list["Follower"]] = relationship("Follower", foreign_keys="[Follower.user_from_id]", back_populates="follower")

    comments: Mapped[list["Comment"]] = relationship("Comment", back_populates="user")
    posts: Mapped[list["Post"]] = relationship("Post", back_populates="user")

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            # do not serialize the password, its a security breach
        }

class Post(db.Model):
    __tablename__ = 'post'
    id: Mapped[int] = mapped_column(primary_key=True)
    #siendo id siempre es un int
    user_id: Mapped[int] = mapped_column(db.ForeignKey("user.id"))

    user: Mapped["User"] = relationship("User", back_populates="posts")
    media_list: Mapped[list["Media"]] = relationship("Media", back_populates="post")
    comment_list: Mapped[list["Comment"]] = relationship("Comment", back_populates="post")

    def serialize(self):
        return {
            "id": self.id,
            # do not serialize the password, its a security breach
        }

class Comment(db.Model):
    __tablename__ = 'comment'
    id: Mapped[int] = mapped_column(primary_key=True)
    comment_text: Mapped[str] = mapped_column(String(120), nullable=False)

    author_id: Mapped[int] = mapped_column(db.ForeignKey("user.id"))
    post_id: Mapped[int] = mapped_column(db.ForeignKey("post.id"))

    user: Mapped["User"] = relationship("User", back_populates="comments")
    post: Mapped["Post"] = relationship("Post", back_populates="comment_list")

    def serialize(self):
        return {
            "id": self.id,
            "comment_text": self.comment_text,
            "author_id": self.author_id,
            "post_id": self.post.id
            # do not serialize the password, its a security breach
        }

class Follower(db.Model):
    __tablename__ = 'follower'
    id: Mapped[int] = mapped_column(primary_key=True)
    user_from_id: Mapped[int] = mapped_column(db.ForeignKey("user.id"), nullable=False)
    user_to_id: Mapped[int] = mapped_column(db.ForeignKey("user.id"), nullable=False)

    #Clave externa de la tabla usuario y su valor id
    follower: Mapped["User"] = relationship("User", foreign_keys=[user_from_id], back_populates="following")
    followed: Mapped["User"] = relationship("User", foreign_keys=[user_to_id], back_populates="followers")

    def serialize(self):
        return {
            "id": self.id,
            " user_from_id": self.user_from_id,
            " user_to_id": self.user_to_id,
            # do not serialize the password, its a security breach
        }

class Media(db.Model):
    __tablename__ = 'media'
    id: Mapped[int] = mapped_column(primary_key=True)
    # type:Mapped[enum]   
    url: Mapped[str] = mapped_column(String(120), nullable=False)
    post_id: Mapped[int] = mapped_column(db.ForeignKey("post.id"))

    post: Mapped["Post"] = relationship("Post", back_populates="media_list")
"""
Orden para correrlo en la terminal:
pipenv install  (solo al principio del proyecto)

pipenv  shell
pipenv run migrate
pipenv run upgrade
pipenv run diagram
ABRIR PUERTOS ANTES DE LEVANTAR PROYECTO
pipenv run start y ya puedes ver la pagina levantada
"""