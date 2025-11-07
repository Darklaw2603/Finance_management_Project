from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from .. import db
from ..models.khoanchi import KhoanChi
from ..models.theloai import TheLoai
import decimal, datetime

chi_bp = Blueprint('chi', __name__, template_folder='../templates')

def current_user():
    from ..models.user import User
    uid = session.get('user_id')
    return User.query.get(uid) if uid else None

@chi_bp.route('/')
def list_all():
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    items = KhoanChi.query.filter_by(user_id=user.id).order_by(KhoanChi.ngay_chi.desc()).all()
    theloais = TheLoai.query.filter_by(loai='chi').all()
    return render_template('khoanchi_list.html', items=items, theloais=theloais)

@chi_bp.route('/add', methods=['GET','POST'])
def add():
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    theloais = TheLoai.query.filter_by(loai='chi').all()
    if request.method == 'POST':
        ten = request.form['tenkhoanchi']
        so_tien = decimal.Decimal(request.form['so_tien'])
        ngay_chi = request.form.get('ngay_chi') or datetime.date.today().isoformat()
        ghi_chu = request.form.get('ghi_chu')
        theloai_id = int(request.form.get('theloai_id')) if request.form.get('theloai_id') else None
        kc = KhoanChi(tenkhoanchi=ten, so_tien=so_tien, ngay_chi=ngay_chi, ghi_chu=ghi_chu, theloai_id=theloai_id, user_id=user.id)
        db.session.add(kc); db.session.commit()
        flash('Thêm khoản chi thành công', 'success')
        return redirect(url_for('chi.list_all'))
    return render_template('khoanchi_form.html', theloais=theloais, action='add')

@chi_bp.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    item = KhoanChi.query.get_or_404(id)
    if item.user_id != user.id:
        flash('Không có quyền', 'danger'); return redirect(url_for('chi.list_all'))
    theloais = TheLoai.query.filter_by(loai='chi').all()
    if request.method == 'POST':
        item.tenkhoanchi = request.form['tenkhoanchi']
        item.so_tien = decimal.Decimal(request.form['so_tien'])
        item.ngay_chi = request.form['ngay_chi']
        item.ghi_chu = request.form.get('ghi_chu')
        item.theloai_id = int(request.form.get('theloai_id')) if request.form.get('theloai_id') else None
        db.session.commit()
        flash('Cập nhật khoản chi thành công', 'success')
        return redirect(url_for('chi.list_all'))
    return render_template('khoanchi_form.html', item=item, theloais=theloais, action='edit')

@chi_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    item = KhoanChi.query.get_or_404(id)
    if item.user_id != user.id:
        flash('Không có quyền', 'danger'); return redirect(url_for('chi.list_all'))
    db.session.delete(item)
    db.session.commit()
    flash('Đã xóa khoản chi', 'info')
    return redirect(url_for('chi.list_all'))
