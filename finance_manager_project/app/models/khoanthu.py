from .. import db
from datetime import date

class KhoanThu(db.Model):
    __tablename__ = 'khoanthu'
    id = db.Column(db.Integer, primary_key=True)
    tenkhoanthu = db.Column(db.String(100), nullable=False)
    so_tien = db.Column(db.Numeric(15,2), nullable=False)
    ngay_thu = db.Column(db.Date, default=date.today, nullable=False)
    ghi_chu = db.Column(db.Text)
    theloai_id = db.Column(db.Integer, db.ForeignKey('theloai.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
