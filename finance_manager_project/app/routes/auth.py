from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from .. import db
from ..models.user import User

auth_bp = Blueprint('auth', __name__, template_folder='../templates')

@auth_bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        email = request.form.get('email')
        if not username or not password:
            flash('Vui lòng nhập username & password', 'warning')
            return redirect(url_for('auth.register'))
        if User.query.filter_by(username=username).first():
            flash('Username đã tồn tại', 'danger')
            return redirect(url_for('auth.register'))
        u = User(username=username, email=email)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        flash('Đăng ký thành công, đăng nhập để tiếp tục', 'success')
        return redirect(url_for('auth.login'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        u = User.query.filter_by(username=username).first()
        if u and u.check_password(password):
            session['user_id'] = u.id
            flash('Đăng nhập thành công', 'success')
            return redirect(url_for('thongke.dashboard'))
        flash('Sai username hoặc password', 'danger')
        return redirect(url_for('auth.login'))
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('Đã đăng xuất', 'info')
    return redirect(url_for('auth.login'))
