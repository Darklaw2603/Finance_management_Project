from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from .. import db
from ..models.khoanthu import KhoanThu
from ..models.theloai import TheLoai
import decimal, datetime

thu_bp = Blueprint('thu', __name__, template_folder='../templates')

def current_user():
    from ..models.user import User
    uid = session.get('user_id')
    return User.query.get(uid) if uid else None

@thu_bp.route('/')
def list_all():
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    items = KhoanThu.query.filter_by(user_id=user.id).order_by(KhoanThu.ngay_thu.desc()).all()
    theloais = TheLoai.query.filter_by(loai='thu').all()
    return render_template('khoanthu_list.html', items=items, theloais=theloais)

@thu_bp.route('/add', methods=['GET','POST'])
def add():
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    theloais = TheLoai.query.filter_by(loai='thu').all()
    if request.method == 'POST':
        ten = request.form['tenkhoanthu']
        so_tien = decimal.Decimal(request.form['so_tien'])
        ngay_thu = request.form.get('ngay_thu') or datetime.date.today().isoformat()
        ghi_chu = request.form.get('ghi_chu')
        theloai_id = int(request.form.get('theloai_id')) if request.form.get('theloai_id') else None
        kt = KhoanThu(tenkhoanthu=ten, so_tien=so_tien, ngay_thu=ngay_thu, ghi_chu=ghi_chu, theloai_id=theloai_id, user_id=user.id)
        db.session.add(kt); db.session.commit()
        flash('Thêm khoản thu thành công', 'success')
        return redirect(url_for('thu.list_all'))
    return render_template('khoanthu_form.html', theloais=theloais, action='add')

@thu_bp.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    k = KhoanThu.query.get_or_404(id)
    if k.user_id != user.id:
        flash('Không có quyền', 'danger'); return redirect(url_for('thu.list_all'))
    theloais = TheLoai.query.filter_by(loai='thu').all()
    if request.method == 'POST':
        k.tenkhoanthu = request.form['tenkhoanthu']
        k.so_tien = decimal.Decimal(request.form['so_tien'])
        k.ngay_thu = request.form['ngay_thu']
        k.ghi_chu = request.form.get('ghi_chu')
        k.theloai_id = int(request.form.get('theloai_id')) if request.form.get('theloai_id') else None
        db.session.commit()
        flash('Cập nhật khoản thu', 'success')
        return redirect(url_for('thu.list_all'))
    return render_template('khoanthu_form.html', item=k, theloais=theloais, action='edit')

@thu_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    k = KhoanThu.query.get_or_404(id)
    if k.user_id != user.id:
        flash('Không có quyền', 'danger'); return redirect(url_for('thu.list_all'))
    db.session.delete(k); db.session.commit()
    flash('Đã xóa khoản thu', 'info')
    return redirect(url_for('thu.list_all'))
