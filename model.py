from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Classroom(Base):
    __tablename__ = "classroom"

    id = Column(Integer, primary_key=True, index=True)
    class_code = Column(String(20), nullable=False, unique =True)
    class_name = Column(String(100), nullable=False)

    students = relationship("Package",back_populates="warehouse")


class Student(Base):
    __tablename__ = "student"

    id = Column(Integer, primary_key=True, index=True)
    student_code = Column(String(100), unique=True, nullable=False, index=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    class_id = Column(Integer,ForeignKey("class_id.id"),nullable=False)
    
    classroom = relationship("Classroom",back_populates="students")
