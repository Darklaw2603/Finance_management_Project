from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from .. import db
from ..models.khoanvay import KhoanVay
from ..models.khoanno import KhoanNo
import decimal, datetime

vayno_bp = Blueprint('vayno', __name__, template_folder='../templates')

def current_user():
    from ..models.user import User
    uid = session.get('user_id')
    return User.query.get(uid) if uid else None

@vayno_bp.route('/')
def list_all():
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    vay = KhoanVay.query.filter_by(user_id=user.id).order_by(KhoanVay.ngay_vay.desc()).all()
    no = KhoanNo.query.filter_by(user_id=user.id).order_by(KhoanNo.ngay_cho_no.desc()).all()
    return render_template('vayno_list.html', vay=vay, no=no)

@vayno_bp.route('/add', methods=['GET','POST'])
def add():
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    kind = request.args.get('type', 'vay')  # 'vay' or 'no'
    if request.method == 'POST':
        ten = request.form['ten']
        so_tien = decimal.Decimal(request.form['so_tien'])
        lai = float(request.form.get('lai_suat') or 0)
        ngay_bat = request.form.get('ngay_bat_dau') or datetime.date.today().isoformat()
        ngay_ket = request.form.get('ngay_ket_thuc') or None
        trang_thai = request.form.get('trang_thai') or 'chua tra'
        ghi_chu = request.form.get('ghi_chu')
        if request.form.get('kind') == 'no':
            kn = KhoanNo(tenkhoanno=ten, so_tien=so_tien, lai_suat=lai, ngay_cho_no=ngay_bat, ngay_thu_no=ngay_ket, trang_thai=trang_thai, ghi_chu=ghi_chu, user_id=user.id)
            db.session.add(kn)
        else:
            kv = KhoanVay(tenkhoanvay=ten, so_tien=so_tien, lai_suat=lai, ngay_vay=ngay_bat, ngay_tra=ngay_ket, trang_thai=trang_thai, ghi_chu=ghi_chu, user_id=user.id)
            db.session.add(kv)
        db.session.commit()
        flash('Đã thêm khoản', 'success')
        return redirect(url_for('vayno.list_all'))
    return render_template('vay_form.html', action='add', kind=kind)

@vayno_bp.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    # try find in vay then no
    item_v = KhoanVay.query.get(id)
    item_n = KhoanNo.query.get(id)
    item = item_v if item_v and item_v.user_id==user.id else (item_n if item_n and item_n.user_id==user.id else None)
    if not item:
        flash('Không tìm thấy hoặc không có quyền', 'danger'); return redirect(url_for('vayno.list_all'))
    if request.method == 'POST':
        ten = request.form['ten']
        so_tien = decimal.Decimal(request.form['so_tien'])
        lai = float(request.form.get('lai_suat') or 0)
        ngay_bat = request.form.get('ngay_bat_dau')
        ngay_ket = request.form.get('ngay_ket_thuc') or None
        trang_thai = request.form.get('trang_thai')
        item.so_tien = so_tien
        item.lai_suat = lai
        # set fields depending on model
        if hasattr(item, 'tenkhoanvay'):
            item.tenkhoanvay = ten
            item.ngay_vay = ngay_bat
            item.ngay_tra = ngay_ket
            item.trang_thai = trang_thai
        else:
            item.tenkhoanno = ten
            item.ngay_cho_no = ngay_bat
            item.ngay_thu_no = ngay_ket
            item.trang_thai = trang_thai
        item.ghi_chu = request.form.get('ghi_chu')
        db.session.commit()
        flash('Cập nhật khoản thành công', 'success')
        return redirect(url_for('vayno.list_all'))
    return render_template('vay_form.html', action='edit', item=item)

@vayno_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    item_v = KhoanVay.query.get(id)
    item_n = KhoanNo.query.get(id)
    if item_v and item_v.user_id==user.id:
        db.session.delete(item_v); db.session.commit(); flash('Đã xóa khoản vay', 'info')
    elif item_n and item_n.user_id==user.id:
        db.session.delete(item_n); db.session.commit(); flash('Đã xóa khoản nợ', 'info')
    else:
        flash('Không tìm thấy hoặc không có quyền', 'danger')
    return redirect(url_for('vayno.list_all'))
