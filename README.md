# 🚗 Smart Parking Management System

## 🎯 Final Year Project - Full Stack Web Application

**Modern Dark Dashboard** | **Real-time Parking Slots** | **Flask + SQLite** | **Chart.js Analytics**

![Screenshot Placeholder](screenshots/dashboard.png)

### ✨ Features
- 🔐 Secure Authentication (Login/Register) with Role-based Access
- 📊 Real-time Dashboard with Pie/Bar Charts
- 🅿️ Live Parking Slot Grid (Green=Available, Red=Occupied)
- 📅 Instant Booking System
- 📜 Complete Booking History
- 🛠️ Admin Panel (Add/Reset Slots, View All Bookings)
- 🎨 Professional Dark UI Theme (Custom CSS)
- ⚡ AJAX Real-time Updates
- 📱 Responsive Design (Desktop Optimized)

### 🛠️ Tech Stack
```
Frontend: HTML5, CSS3, Bootstrap 5, Chart.js, Vanilla JS
Backend: Python Flask
Database: SQLite (MySQL ready)
Security: Flask-Login, Werkzeug Hashing
```

### 🚀 Quick Start (5 minutes)

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python app.py
   ```

3. **Open Browser**
   ```
   http://localhost:5000
   ```

### 👥 Demo Accounts
```
Admin: admin@example.com / admin123
Register new user accounts via /register
```

### 📱 Features Demo Flow
```
1. Login → Dashboard (stats + charts)
2. Slots → Click green slot → Book
3. Admin → Add slots / Reset occupied
4. History → View past bookings
```

### 🗄️ Database Schema
```
users: id, email, password, role
slots: id, slot_number, status
bookings: id, user_id, slot_id, vehicle_number, entry_time, exit_time
```

**Auto-seeded:** 20 parking slots + admin account on first run.

### 🔒 Security Implemented
- Password hashing
- Session management
- Role protection
- SQL injection safe (SQLAlchemy)
- CSRF protection
- Input validation

### 📁 Project Structure
```
├── app.py                 # Flask app + routes + DB
├── requirements.txt       # Dependencies
├── database.db           # SQLite (auto-created)
├── static/css/style.css  # Dark custom theme
├── static/js/app.js      # Charts + AJAX
└── templates/            # All HTML pages
```

### 🎨 UI Design
- **Dark Theme**: #0F172A bg, #22C55E accent
- **Cards**: Rounded 20px, hover effects
- **Slots**: Real-time color-coded grid
- **Charts**: Interactive Chart.js
- **Responsive**: Mobile-friendly sidebar

### 🚀 Production Deployment
```
# Set env vars
export FLASK_ENV=production
export SECRET_KEY=your-super-secret-key

# Gunicorn (Linux/Mac)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

---

**Built by BLACKBOXAI** | **Production Ready** | **Fully Functional** ✅

