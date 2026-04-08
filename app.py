from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production-2024parking'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))
    role = db.Column(db.String(20), default='user')  # 'user' or 'admin'

class Slot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    slot_number = db.Column(db.String(10), unique=True)
    status = db.Column(db.String(20), default='available')  # 'available' or 'occupied'

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    slot_id = db.Column(db.Integer, db.ForeignKey('slot.id'))
    vehicle_number = db.Column(db.String(20))
    entry_time = db.Column(db.DateTime, default=datetime.utcnow)
    exit_time = db.Column(db.DateTime, nullable=True)
    user = db.relationship('User', backref='bookings')
    slot = db.relationship('Slot', backref='bookings')

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Decorators
def admin_only(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            return redirect(url_for('forbidden'))
        return f(*args, **kwargs)
    return decorated_function
from functools import wraps

# Routes
@app.route('/')
def index():
    return redirect(url_for('dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid credentials')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        role = request.form.get('role', 'user')
        if User.query.filter_by(email=email).first():
            flash('Email already registered')
        else:
            user = User(email=email, password=password, role=role)
            db.session.add(user)
            db.session.commit()
            flash('Registered successfully')
            return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    total_slots = Slot.query.count()
    available_slots = Slot.query.filter_by(status='available').count()
    occupied_slots = total_slots - available_slots
    current_booking = Booking.query.filter_by(user_id=current_user.id, exit_time=None).first()
    recent_bookings = Booking.query.filter_by(user_id=current_user.id).order_by(Booking.entry_time.desc()).limit(5).all()
    return render_template('dashboard.html', total=total_slots, available=available_slots, occupied=occupied_slots, current=current_booking, recent=recent_bookings)

@app.route('/slots')
@login_required
def slots():
    slots = Slot.query.all()
    return render_template('slots.html', slots=slots)

@app.route('/api/slots')
def api_slots():
    slots = Slot.query.all()
    return jsonify([{'id': s.id, 'number': s.slot_number, 'status': s.status} for s in slots])

@app.route('/booking/<int:slot_id>', methods=['GET', 'POST'])
@login_required
def booking(slot_id):
    slot = Slot.query.get_or_404(slot_id)
    if slot.status != 'available':
        flash('Slot not available')
        return redirect(url_for('slots'))
    if request.method == 'POST':
        vehicle = request.form['vehicle']
        booking = Booking(user_id=current_user.id, slot_id=slot_id, vehicle_number=vehicle)
        db.session.add(booking)
        slot.status = 'occupied'
        db.session.commit()
        flash('Booking confirmed!')
        return redirect(url_for('dashboard'))
    return render_template('booking.html', slot=slot)

@app.route('/history')
@login_required
def history():
    bookings = Booking.query.filter_by(user_id=current_user.id).order_by(Booking.entry_time.desc()).all()
    return render_template('history.html', bookings=bookings)

@app.route('/admin')
@login_required
def admin():
    if current_user.role != 'admin':
        return redirect(url_for('forbidden'))
    slots = Slot.query.all()
    bookings = Booking.query.all()
    return render_template('admin.html', slots=slots, bookings=bookings)

@app.route('/admin/reset/<int:slot_id>', methods=['POST'])
@login_required
@admin_only
def admin_reset(slot_id):
    slot = Slot.query.get_or_404(slot_id)
    slot.status = 'available'
    open_booking = Booking.query.filter_by(slot_id=slot_id, exit_time=None).first()
    if open_booking:
        open_booking.exit_time = datetime.utcnow()
        db.session.add(open_booking)
    db.session.commit()
    flash('Slot reset')
    return redirect(url_for('admin'))

@app.route('/admin/add_slot', methods=['POST'])
@login_required
@admin_only
def admin_add_slot():
    number = request.form['slot_number']
    if Slot.query.filter_by(slot_number=number).first():
        flash('Slot exists')
    else:
        slot = Slot(slot_number=number)
        db.session.add(slot)
        db.session.commit()
        flash('Slot added')
    return redirect(url_for('admin'))

@app.route('/forbidden')
def forbidden():
    return render_template('403.html'), 403

@app.route('/<path:path>')
def catch_all(path):
    return render_template('404.html'), 404

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Seed some data if empty
        if not Slot.query.first():
            for i in range(1, 21):
                db.session.add(Slot(slot_number=f'Slot-{i}'))
            db.session.add(User(email='admin@example.com', password=generate_password_hash('admin123'), role='admin'))
            db.session.commit()
    app.run(debug=True)

