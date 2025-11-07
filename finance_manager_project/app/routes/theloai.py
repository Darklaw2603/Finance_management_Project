from flask import Blueprint, render_template, request, redirect, url_for, flash
from .. import db
from ..models.theloai import TheLoai

theloai_bp = Blueprint('theloai', __name__, template_folder='../templates')

@theloai_bp.route('/')
def list_all():
    items = TheLoai.query.all()
    return render_template('theloai_list.html', items=items)

@theloai_bp.route('/add', methods=['GET','POST'])
def add():
    if request.method == 'POST':
        tentl = request.form['tentheloai'].strip()
        loai = request.form['loai']
        if not tentl:
            flash('Tên rỗng', 'warning')
            return redirect(url_for('theloai.add'))
        if TheLoai.query.filter_by(tentheloai=tentl, loai=loai).first():
            flash('Trùng thể loại', 'danger')
            return redirect(url_for('theloai.add'))
        t = TheLoai(tentheloai=tentl, loai=loai)
        db.session.add(t)
        db.session.commit()
        flash('Thêm thể loại thành công', 'success')
        return redirect(url_for('theloai.list_all'))
    return render_template('theloai_form.html', action='add')

@theloai_bp.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):
    item = TheLoai.query.get_or_404(id)
    if request.method == 'POST':
        item.tentheloai = request.form['tentheloai']
        item.loai = request.form['loai']
        db.session.commit()
        flash('Cập nhật thành công', 'success')
        return redirect(url_for('theloai.list_all'))
    return render_template('theloai_form.html', action='edit', item=item)

@theloai_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    item = TheLoai.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    flash('Xóa thể loại', 'info')
    return redirect(url_for('theloai.list_all'))
