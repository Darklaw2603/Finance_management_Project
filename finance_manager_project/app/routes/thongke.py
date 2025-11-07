from flask import Blueprint, render_template, session, jsonify, url_for, redirect, request
from ..models.khoanthu import KhoanThu
from ..models.khoanchi import KhoanChi
from .. import db
from datetime import datetime, timedelta
import calendar

thongke_bp = Blueprint('thongke', __name__, template_folder='../templates')

def current_user():
    from ..models.user import User
    uid = session.get('user_id')
    return User.query.get(uid) if uid else None

@thongke_bp.route('/dashboard')
def dashboard():
    user = current_user()
    if not user:
        return redirect(url_for('auth.login'))
    total_thu = db.session.query(db.func.coalesce(db.func.sum(KhoanThu.so_tien), 0)).filter_by(user_id=user.id).scalar()
    total_chi = db.session.query(db.func.coalesce(db.func.sum(KhoanChi.so_tien), 0)).filter_by(user_id=user.id).scalar()
    return render_template('thongke.html', total_thu=float(total_thu), total_chi=float(total_chi))

def parse_date(s):
    if not s:
        return None
    try:
        return datetime.strptime(s, '%Y-%m-%d').date()
    except:
        return None

@thongke_bp.route('/api/summary')
def api_summary():
    user = current_user()
    if not user:
        return jsonify({'error':'unauthorized'}), 401
    start = parse_date(request.args.get('start')) or (datetime.today().date() - timedelta(days=30))
    end = parse_date(request.args.get('end')) or datetime.today().date()
    gran = request.args.get('gran', 'day')

    labels = []
    values_thu = []
    values_chi = []

    cur = start
    if gran == 'day':
        while cur <= end:
            labels.append(cur.isoformat())
            s_thu = db.session.query(db.func.coalesce(db.func.sum(KhoanThu.so_tien),0)).filter(
                KhoanThu.user_id==user.id, KhoanThu.ngay_thu==cur).scalar()
            s_chi = db.session.query(db.func.coalesce(db.func.sum(KhoanChi.so_tien),0)).filter(
                KhoanChi.user_id==user.id, KhoanChi.ngay_chi==cur).scalar()
            values_thu.append(float(s_thu))
            values_chi.append(float(s_chi))
            cur = cur + timedelta(days=1)
    elif gran == 'month':
        y = start.year; m = start.month
        end_y = end.year; end_m = end.month
        while (y < end_y) or (y==end_y and m<=end_m):
            labels.append(f"{y}-{m:02d}")
            first = datetime(y, m, 1).date()
            last_day = calendar.monthrange(y, m)[1]
            last = datetime(y, m, last_day).date()
            s_thu = db.session.query(db.func.coalesce(db.func.sum(KhoanThu.so_tien),0)).filter(
                KhoanThu.user_id==user.id, KhoanThu.ngay_thu.between(first, last)).scalar()
            s_chi = db.session.query(db.func.coalesce(db.func.sum(KhoanChi.so_tien),0)).filter(
                KhoanChi.user_id==user.id, KhoanChi.ngay_chi.between(first, last)).scalar()
            values_thu.append(float(s_thu))
            values_chi.append(float(s_chi))
            if m==12:
                y += 1; m = 1
            else:
                m += 1
    elif gran == 'year':
        y = start.year
        while y <= end.year:
            labels.append(str(y))
            first = datetime(y,1,1).date()
            last = datetime(y,12,31).date()
            s_thu = db.session.query(db.func.coalesce(db.func.sum(KhoanThu.so_tien),0)).filter(
                KhoanThu.user_id==user.id, KhoanThu.ngay_thu.between(first, last)).scalar()
            s_chi = db.session.query(db.func.coalesce(db.func.sum(KhoanChi.so_tien),0)).filter(
                KhoanChi.user_id==user.id, KhoanChi.ngay_chi.between(first, last)).scalar()
            values_thu.append(float(s_thu))
            values_chi.append(float(s_chi))
            y += 1
    else:
        return jsonify({'error':'invalid granularity'}), 400

    return jsonify({'labels': labels, 'thu': values_thu, 'chi': values_chi})

@thongke_bp.route('/api/pie/<kind>')
def api_pie(kind):
    user = current_user()
    if not user:
        return jsonify({'error':'unauthorized'}), 401
    if kind == 'thu':
        sql = "SELECT t.tentheloai, COALESCE(SUM(k.so_tien),0) as tong FROM theloai t LEFT JOIN khoanthu k ON t.id=k.theloai_id AND k.user_id=%s WHERE t.loai='thu' GROUP BY t.id"
    else:
        sql = "SELECT t.tentheloai, COALESCE(SUM(k.so_tien),0) as tong FROM theloai t LEFT JOIN khoanchi k ON t.id=k.theloai_id AND k.user_id=%s WHERE t.loai='chi' GROUP BY t.id"
    res = db.session.execute(sql, (user.id,))
    labels = []; values = []
    for row in res:
        labels.append(row[0])
        values.append(float(row[1] or 0))
    return jsonify({'labels': labels, 'values': values})
