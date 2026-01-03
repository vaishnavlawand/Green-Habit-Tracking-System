from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import json

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Database initialization
def init_db():
    conn = sqlite3.connect('habit_tracker.db')
    cursor = conn.cursor()

    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            points INTEGER DEFAULT 0,
            registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            current_streak INTEGER DEFAULT 0,
            is_admin BOOLEAN DEFAULT FALSE
        )
    ''')

    # Habits table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) NOT NULL,
            description TEXT,
            points INTEGER NOT NULL,
            category VARCHAR(50),
            is_active BOOLEAN DEFAULT TRUE,
            created_by INTEGER,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (created_by) REFERENCES users (id)
        )
    ''')

    # User habits progress table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            habit_id INTEGER,
            completion_date DATE,
            points_earned INTEGER,
            completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (habit_id) REFERENCES habits (id)
        )
    ''')

    # Badges table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS badges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(50) NOT NULL,
            description TEXT,
            threshold INTEGER NOT NULL,
            icon VARCHAR(10),
            color VARCHAR(7),
            is_active BOOLEAN DEFAULT TRUE,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # User badges table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_badges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            badge_id INTEGER,
            earned_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (badge_id) REFERENCES badges (id)
        )
    ''')

    # Insert default habits
    default_habits = [
        ("Turn off lights when leaving room", "Save energy by switching off lights in unoccupied rooms", 10, "Energy Conservation"),
        ("Use reusable water bottle", "Avoid single-use plastic bottles by using a reusable one", 15, "Waste Reduction"),
        ("Walk or bike instead of driving", "Choose eco-friendly transportation for short distances", 25, "Sustainable Transportation"),
        ("Take shorter showers", "Conserve water by reducing shower time to 5 minutes or less", 12, "Water Conservation"),
        ("Unplug electronics when not in use", "Prevent phantom energy consumption by unplugging devices", 8, "Energy Conservation"),
        ("Use cloth bags for shopping", "Replace plastic bags with reusable cloth alternatives", 18, "Waste Reduction"),
        ("Eat a plant-based meal", "Choose a vegetarian or vegan meal to reduce carbon footprint", 20, "Green Living"),
        ("Recycle paper and cardboard", "Properly sort and recycle paper materials", 10, "Waste Reduction")
    ]

    cursor.execute("SELECT COUNT(*) FROM habits")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("INSERT INTO habits (name, description, points, category) VALUES (?, ?, ?, ?)", default_habits)

    # Insert default badges
    default_badges = [
        ("Beginner", "Start your eco journey", 0, "🌱", "#90EE90"),
        ("Eco Warrior", "Committed to green habits", 100, "⚔️", "#32CD32"),
        ("Green Champion", "Leading by example", 500, "🏆", "#228B22"),
        ("Environmental Leader", "Making a real difference", 1000, "👑", "#006400")
    ]

    cursor.execute("SELECT COUNT(*) FROM badges")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("INSERT INTO badges (name, description, threshold, icon, color) VALUES (?, ?, ?, ?, ?)", default_badges)

    # Insert default admin user
    cursor.execute("SELECT COUNT(*) FROM users WHERE username = ?", ("admin",))
    if cursor.fetchone()[0] == 0:
        admin_hash = generate_password_hash("admin123")
        cursor.execute("INSERT INTO users (username, email, password_hash, is_admin) VALUES (?, ?, ?, ?)", 
                      ("admin", "admin@ecotracker.com", admin_hash, True))

    conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect('habit_tracker.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        if not username or not email or not password:
            flash('All fields are required!')
            return render_template('register.html')

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM users WHERE username = ? OR email = ?", (username, email))
        if cursor.fetchone():
            flash('Username or email already exists!')
            conn.close()
            return render_template('register.html')

        password_hash = generate_password_hash(password)
        cursor.execute("INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)", 
                      (username, email, password_hash))
        conn.commit()
        conn.close()

        flash('Registration successful! Please login.')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['is_admin'] = bool(user['is_admin'])

            if user['is_admin']:
                return redirect(url_for('admin_dashboard'))
            else:
                return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!')

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# USER ROUTES
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    user_id = session['user_id']
    cursor.execute("SELECT points, current_streak FROM users WHERE id = ?", (user_id,))
    user_stats = cursor.fetchone()

    cursor.execute("SELECT COUNT(*) as total FROM user_habits WHERE user_id = ?", (user_id,))
    total_completed = cursor.fetchone()['total']

    cursor.execute('''
        SELECT b.name, b.icon, b.color FROM user_badges ub
        JOIN badges b ON ub.badge_id = b.id
        WHERE ub.user_id = ? AND b.is_active = 1
    ''', (user_id,))
    badges = cursor.fetchall()

    cursor.execute('''
        SELECT h.name, uh.completion_date, uh.points_earned
        FROM user_habits uh
        JOIN habits h ON uh.habit_id = h.id
        WHERE uh.user_id = ?
        ORDER BY uh.completed_at DESC
        LIMIT 5
    ''', (user_id,))
    recent_activity = cursor.fetchall()

    conn.close()

    return render_template('dashboard.html', 
                         user_stats=user_stats, 
                         total_completed=total_completed, 
                         badges=badges,
                         recent_activity=recent_activity)

@app.route('/habits')
def habits():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM habits WHERE is_active = 1")
    habits = cursor.fetchall()

    user_id = session['user_id']
    today = datetime.now().strftime('%Y-%m-%d')
    cursor.execute('''
        SELECT habit_id FROM user_habits 
        WHERE user_id = ? AND completion_date = ?
    ''', (user_id, today))
    completed_today = [row['habit_id'] for row in cursor.fetchall()]

    conn.close()

    return render_template('habits.html', habits=habits, completed_today=completed_today)

@app.route('/complete_habit', methods=['POST'])
def complete_habit():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))

    data = request.get_json()
    habit_id = data['habit_id']
    user_id = session['user_id']
    today = datetime.now().strftime('%Y-%m-%d')

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT id FROM user_habits 
        WHERE user_id = ? AND habit_id = ? AND completion_date = ?
    ''', (user_id, habit_id, today))

    if cursor.fetchone():
        conn.close()
        return jsonify({'success': False, 'message': 'Habit already completed today!'})

    cursor.execute("SELECT points FROM habits WHERE id = ?", (habit_id,))
    habit = cursor.fetchone()
    points = habit['points']

    cursor.execute('''
        INSERT INTO user_habits (user_id, habit_id, completion_date, points_earned)
        VALUES (?, ?, ?, ?)
    ''', (user_id, habit_id, today, points))

    cursor.execute('''
        UPDATE users SET points = points + ? WHERE id = ?
    ''', (points, user_id))

    cursor.execute("SELECT points FROM users WHERE id = ?", (user_id,))
    total_points = cursor.fetchone()['points']

    cursor.execute('''
        SELECT b.id FROM badges b
        LEFT JOIN user_badges ub ON b.id = ub.badge_id AND ub.user_id = ?
        WHERE b.threshold <= ? AND ub.id IS NULL AND b.is_active = 1
        ORDER BY b.threshold DESC
    ''', (user_id, total_points))

    new_badges = cursor.fetchall()
    for badge in new_badges:
        cursor.execute('''
            INSERT INTO user_badges (user_id, badge_id) VALUES (?, ?)
        ''', (user_id, badge['id']))

    conn.commit()
    conn.close()

    return jsonify({'success': True, 'points': points, 'new_badges': len(new_badges)})

@app.route('/leaderboard')
def leaderboard():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT username, points FROM users 
        WHERE is_admin = 0
        ORDER BY points DESC 
        LIMIT 20
    ''')
    top_users = cursor.fetchall()

    user_id = session['user_id']
    cursor.execute('''
        SELECT COUNT(*) + 1 as rank FROM users 
        WHERE points > (SELECT points FROM users WHERE id = ?) AND is_admin = 0
    ''', (user_id,))
    user_rank = cursor.fetchone()['rank']

    conn.close()

    return render_template('leaderboard.html', top_users=top_users, user_rank=user_rank)

@app.route('/profile')
def profile():
    if 'user_id' not in session or session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    user_id = session['user_id']
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    if not user:
        flash('User not found!')
        return redirect(url_for('login'))

    cursor.execute('''
        SELECT b.name, b.icon, b.color, b.description FROM user_badges ub
        JOIN badges b ON ub.badge_id = b.id
        WHERE ub.user_id = ? AND b.is_active = 1
    ''', (user_id,))
    badges = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) as total FROM user_habits WHERE user_id = ?", (user_id,))
    total_habits = cursor.fetchone()['total']

    conn.close()

    return render_template('profile.html', user=user, badges=badges, total_habits=total_habits)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/tutorial')
def tutorial():
    return render_template('tutorial.html')

# ADMIN ROUTES
@app.route('/admin/dashboard')
def admin_dashboard():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) as total FROM users WHERE is_admin = 0")
    total_users = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) as total FROM habits WHERE is_active = 1")
    total_habits = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) as total FROM user_habits")
    total_completions = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) as total FROM badges WHERE is_active = 1")
    total_badges = cursor.fetchone()['total']

    cursor.execute('''
        SELECT username, registration_date FROM users 
        WHERE is_admin = 0 
        ORDER BY registration_date DESC 
        LIMIT 5
    ''')
    recent_users = cursor.fetchall()

    cursor.execute('''
        SELECT username, points FROM users 
        WHERE is_admin = 0 
        ORDER BY points DESC 
        LIMIT 5
    ''')
    top_performers = cursor.fetchall()

    cursor.execute('''
        SELECT h.name, COUNT(uh.id) as completions
        FROM habits h
        LEFT JOIN user_habits uh ON h.id = uh.habit_id
        WHERE h.is_active = 1
        GROUP BY h.id, h.name
        ORDER BY completions DESC
        LIMIT 5
    ''')
    popular_habits = cursor.fetchall()

    conn.close()

    return render_template('admin_dashboard.html', 
                         total_users=total_users, 
                         total_habits=total_habits, 
                         total_completions=total_completions,
                         total_badges=total_badges,
                         recent_users=recent_users,
                         top_performers=top_performers,
                         popular_habits=popular_habits)

@app.route('/admin/users')
def admin_users():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT u.id, u.username, u.email, u.points, u.registration_date, u.current_streak,
               COUNT(uh.id) as total_habits
        FROM users u
        LEFT JOIN user_habits uh ON u.id = uh.user_id
        WHERE u.is_admin = 0
        GROUP BY u.id
        ORDER BY u.registration_date DESC
    ''')
    users = cursor.fetchall()

    conn.close()

    return render_template('admin_users.html', users=users)

@app.route('/admin/delete_user/<int:user_id>', methods=['POST'])
def admin_delete_user(user_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM user_habits WHERE user_id = ?", (user_id,))
    cursor.execute("DELETE FROM user_badges WHERE user_id = ?", (user_id,))
    cursor.execute("DELETE FROM users WHERE id = ? AND is_admin = 0", (user_id,))

    conn.commit()
    conn.close()

    flash('User deleted successfully!')
    return redirect(url_for('admin_users'))

@app.route('/admin/habits')
def admin_habits():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT h.*, COUNT(uh.id) as completions
        FROM habits h
        LEFT JOIN user_habits uh ON h.id = uh.habit_id
        GROUP BY h.id
        ORDER BY h.category, h.name
    ''')
    habits = cursor.fetchall()

    conn.close()

    return render_template('admin_habits.html', habits=habits)

@app.route('/admin/add_habit', methods=['POST'])
def admin_add_habit():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    name = request.form['name']
    description = request.form['description']
    points = request.form['points']
    category = request.form['category']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO habits (name, description, points, category, created_by)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, description, points, category, session['user_id']))

    conn.commit()
    conn.close()

    flash('Habit added successfully!')
    return redirect(url_for('admin_habits'))

@app.route('/admin/edit_habit/<int:habit_id>', methods=['POST'])
def admin_edit_habit(habit_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    name = request.form['name']
    description = request.form['description']
    points = request.form['points']
    category = request.form['category']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        UPDATE habits SET name = ?, description = ?, points = ?, category = ?
        WHERE id = ?
    ''', (name, description, points, category, habit_id))

    conn.commit()
    conn.close()

    flash('Habit updated successfully!')
    return redirect(url_for('admin_habits'))

@app.route('/admin/delete_habit/<int:habit_id>', methods=['POST'])
def admin_delete_habit(habit_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("UPDATE habits SET is_active = 0 WHERE id = ?", (habit_id,))

    conn.commit()
    conn.close()

    flash('Habit deactivated successfully!')
    return redirect(url_for('admin_habits'))

@app.route('/admin/badges')
def admin_badges():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT b.*, COUNT(ub.id) as earned_count
        FROM badges b
        LEFT JOIN user_badges ub ON b.id = ub.badge_id
        GROUP BY b.id
        ORDER BY b.threshold
    ''')
    badges = cursor.fetchall()

    conn.close()

    return render_template('admin_badges.html', badges=badges)

@app.route('/admin/add_badge', methods=['POST'])
def admin_add_badge():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    name = request.form['name']
    description = request.form['description']
    threshold = request.form['threshold']
    icon = request.form['icon']
    color = request.form['color']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO badges (name, description, threshold, icon, color)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, description, threshold, icon, color))

    conn.commit()
    conn.close()

    flash('Badge added successfully!')
    return redirect(url_for('admin_badges'))

@app.route('/admin/edit_badge/<int:badge_id>', methods=['POST'])
def admin_edit_badge(badge_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    name = request.form['name']
    description = request.form['description']
    threshold = request.form['threshold']
    icon = request.form['icon']
    color = request.form['color']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        UPDATE badges SET name = ?, description = ?, threshold = ?, icon = ?, color = ?
        WHERE id = ?
    ''', (name, description, threshold, icon, color, badge_id))

    conn.commit()
    conn.close()

    flash('Badge updated successfully!')
    return redirect(url_for('admin_badges'))

@app.route('/admin/delete_badge/<int:badge_id>', methods=['POST'])
def admin_delete_badge(badge_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("UPDATE badges SET is_active = 0 WHERE id = ?", (badge_id,))

    conn.commit()
    conn.close()

    flash('Badge deactivated successfully!')
    return redirect(url_for('admin_badges'))

@app.route('/admin/reports')
def admin_reports():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT u.username, h.name as habit_name, uh.completion_date, uh.points_earned, uh.completed_at
        FROM user_habits uh
        JOIN users u ON uh.user_id = u.id
        JOIN habits h ON uh.habit_id = h.id
        ORDER BY uh.completed_at DESC
        LIMIT 50
    ''')
    recent_activity = cursor.fetchall()

    cursor.execute('''
        SELECT strftime('%Y-%m', uh.completed_at) as month, 
               COUNT(*) as completions,
               COUNT(DISTINCT uh.user_id) as active_users,
               SUM(uh.points_earned) as total_points
        FROM user_habits uh
        GROUP BY strftime('%Y-%m', uh.completed_at)
        ORDER BY month DESC
        LIMIT 12
    ''')
    monthly_stats = cursor.fetchall()

    cursor.execute('''
        SELECT h.category, COUNT(uh.id) as completions, AVG(h.points) as avg_points
        FROM habits h
        LEFT JOIN user_habits uh ON h.id = uh.habit_id
        WHERE h.is_active = 1
        GROUP BY h.category
        ORDER BY completions DESC
    ''')
    category_stats = cursor.fetchall()

    conn.close()

    return render_template('admin_reports.html', 
                         recent_activity=recent_activity,
                         monthly_stats=monthly_stats,
                         category_stats=category_stats)

@app.route('/admin/export_data')
def admin_export_data():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT u.username, u.email, u.points, u.registration_date,
               h.name as habit_name, h.category, uh.completion_date, uh.points_earned
        FROM user_habits uh
        JOIN users u ON uh.user_id = u.id
        JOIN habits h ON uh.habit_id = h.id
        WHERE u.is_admin = 0
        ORDER BY u.username, uh.completion_date DESC
    ''')

    data = cursor.fetchall()
    conn.close()

    export_data = []
    for row in data:
        export_data.append({
            'username': row['username'],
            'email': row['email'],
            'user_points': row['points'],
            'registration_date': row['registration_date'],
            'habit_name': row['habit_name'],
            'category': row['category'],
            'completion_date': row['completion_date'],
            'points_earned': row['points_earned']
        })

    return jsonify(export_data)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
