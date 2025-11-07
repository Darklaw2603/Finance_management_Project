from .. import db

class KhoanNo(db.Model):
    __tablename__ = 'khoanno'
    id = db.Column(db.Integer, primary_key=True)
    tenkhoanno = db.Column(db.String(100), nullable=False)
    so_tien = db.Column(db.Numeric(15,2), nullable=False)
    lai_suat = db.Column(db.Float)
    ngay_cho_no = db.Column(db.Date, nullable=False)
    ngay_thu_no = db.Column(db.Date)
    trang_thai = db.Column(db.String(50))
    ghi_chu = db.Column(db.Text)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
