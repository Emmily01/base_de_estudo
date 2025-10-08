from app import db
from sqlalchemy import Table, Column, ForeignKey, String, Integer
from sqlalchemy.orm import relationship, Mapped, mapped_column

# Tabela associativa (N:N)
student_course_table = Table(
    "student_course",
    db.metadata,
    Column("student_id", ForeignKey("students.id"), primary_key=True),
    Column("course_id", ForeignKey("courses.id"), primary_key=True),
)

class User(db.Model):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True)
    recipes = relationship("Recipe", back_populates="user")

    gerente_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=True)
    gerenciados = relationship("User", back_populates="gerente", remote_side=[id])
    gerente = relationship("User", back_populates="gerenciados")

class Recipe(db.Model):
    __tablename__ = "recipes"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user = relationship("User", back_populates="recipes")

class Student(db.Model):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    age: Mapped[int] = mapped_column(Integer)
    courses = relationship("Course", secondary=student_course_table, back_populates="students")

class Course(db.Model):
    __tablename__ = "courses"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    students = relationship("Student", secondary=student_course_table, back_populates="courses")
