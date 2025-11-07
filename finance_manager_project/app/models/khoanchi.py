from .. import db
from datetime import date

class KhoanChi(db.Model):
    __tablename__ = 'khoanchi'
    id = db.Column(db.Integer, primary_key=True)
    tenkhoanchi = db.Column(db.String(100), nullable=False)
    so_tien = db.Column(db.Numeric(15,2), nullable=False)
    ngay_chi = db.Column(db.Date, default=date.today, nullable=False)
    ghi_chu = db.Column(db.Text)
    theloai_id = db.Column(db.Integer, db.ForeignKey('theloai.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
