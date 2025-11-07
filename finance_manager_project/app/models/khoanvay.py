from .. import db

class KhoanVay(db.Model):
    __tablename__ = 'khoanvay'
    id = db.Column(db.Integer, primary_key=True)
    tenkhoanvay = db.Column(db.String(100), nullable=False)
    so_tien = db.Column(db.Numeric(15,2), nullable=False)
    lai_suat = db.Column(db.Float)
    ngay_vay = db.Column(db.Date, nullable=False)
    ngay_tra = db.Column(db.Date)
    trang_thai = db.Column(db.String(50))
    ghi_chu = db.Column(db.Text)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
