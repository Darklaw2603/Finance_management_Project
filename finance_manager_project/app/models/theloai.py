from .. import db

class TheLoai(db.Model):
    __tablename__ = 'theloai'
    id = db.Column(db.Integer, primary_key=True)
    tentheloai = db.Column(db.String(100), nullable=False)
    loai = db.Column(db.Enum('thu','chi','vay','no'), nullable=False)
