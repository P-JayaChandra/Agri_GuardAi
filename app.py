import os
import json
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

from config import Config
from database import get_db, init_db
from risk_engine import RiskEngine
from ai_service import AIService
from weather_service import WeatherService
from market_service import MarketService

app = Flask(__name__)
app.config.from_object(Config)

# Ensure database and upload folders exist
with app.app_context():
    init_db()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def get_current_user():
    user_id = session.get('user_id')
    if not user_id:
        return None
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    return user

# Helper decorator or check for login
def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            # Auto-login demo farmer Chandu if session is empty for smooth hackathon testing
            conn = get_db()
            chandu = conn.execute('SELECT * FROM users WHERE username = ?', ('chandu',)).fetchone()
            conn.close()
            if chandu:
                session['user_id'] = chandu['id']
                session['user_name'] = chandu['name']
                session['user_role'] = chandu['role']
                session['user_lang'] = chandu['language']
            else:
                return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    user = get_current_user()
    return render_template('index.html', user=user)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()
        
        conn = get_db()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()

        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_role'] = user['role']
            session['user_lang'] = user['language']
            flash('Logged in successfully!', 'success')
            if user['role'] == 'expert':
                return redirect(url_for('expert_dashboard'))
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'danger')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        name = request.form['name'].strip()
        password = request.form['password'].strip()
        role = request.form.get('role', 'farmer')
        language = request.form.get('language', 'te')
        location = request.form.get('location', 'Vijayawada')

        conn = get_db()
        existing = conn.execute('SELECT id FROM users WHERE username = ?', (username,)).fetchone()
        if existing:
            conn.close()
            flash('Username already registered', 'danger')
            return render_template('register.html')

        hashed_pw = generate_password_hash(password)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO users (username, password_hash, name, role, language, location)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (username, hashed_pw, name, role, language, location))
        user_id = cursor.lastrowid

        if role == 'farmer':
            # Create default primary field for new farmer
            cursor.execute('''
                INSERT INTO fields (
                    user_id, field_name, crop_name, variety, field_size_acres,
                    growth_stage, sowing_date, location, irrigation, soil_type, season, is_primary
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (user_id, 'Primary Field', 'Rice', 'BPT-5204', 2.5, 'Tillering', '15 July 2026', location, 'Borewell', 'Clay Loam', 'Kharif', 1))

        conn.commit()
        conn.close()

        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    user_id = session['user_id']
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()

    # Get farmer fields
    fields = conn.execute('SELECT * FROM fields WHERE user_id = ? ORDER BY is_primary DESC, id ASC', (user_id,)).fetchall()
    fields = [dict(f) for f in fields]
    
    selected_field_id = request.args.get('field_id', type=int)
    if selected_field_id:
        active_field = next((f for f in fields if f['id'] == selected_field_id), fields[0] if fields else None)
    else:
        active_field = fields[0] if fields else None

    # Get weather data for active field location
    location = active_field['location'] if active_field else 'Vijayawada'
    weather = WeatherService.get_current_weather(location)

    # Calculate overall risk score using RiskEngine
    risk = RiskEngine.calculate_overall_risk(
        disease_risk=72,
        climate_risk=81,
        soil_risk=34,
        water_stress=45,
        growth_stage=active_field['growth_stage'] if active_field else 'Tillering'
    )

    # Get Health History for chart
    health_history = []
    if active_field:
        h_rows = conn.execute('''
            SELECT score, recorded_date FROM health_history 
            WHERE field_id = ? ORDER BY id ASC
        ''', (active_field['id'],)).fetchall()
        health_history = [dict(h) for h in h_rows]

    # Get Smart Alert
    alert = None
    if active_field:
        alert_row = conn.execute('''
            SELECT * FROM alerts WHERE field_id = ? AND status = 'active' ORDER BY id DESC LIMIT 1
        ''', (active_field['id'],)).fetchone()
        if alert_row:
            alert = dict(alert_row)
            alert['action_plan'] = json.loads(alert['action_plan_json'])

    # Get Market Prices & Best price calculation
    crop_name = active_field['crop_name'] if active_field else 'Rice'
    market_prices = MarketService.get_market_prices(crop_name)
    best_market = max(market_prices, key=lambda x: x['price_per_quintal']) if market_prices else None
    
    # Calculate livelihood difference compared to local market (Vijayawada)
    livelihood = MarketService.calculate_livelihood_delta(crop_name=crop_name, produce_quintals=50, base_market_name="Vijayawada")

    conn.close()

    return render_template(
        'dashboard.html',
        user=user,
        fields=fields,
        active_field=active_field,
        weather=weather,
        risk=risk,
        health_history=health_history,
        alert=alert,
        market_prices=market_prices,
        best_market=best_market,
        livelihood=livelihood
    )

@app.route('/field/add', methods=['GET', 'POST'])
@login_required
def add_field():
    if request.method == 'POST':
        user_id = session['user_id']
        field_name = request.form['field_name'].strip()
        crop_name = request.form['crop_name'].strip()
        variety = request.form['variety'].strip()
        field_size_acres = float(request.form['field_size_acres'])
        growth_stage = request.form['growth_stage']
        sowing_date = request.form['sowing_date']
        location = request.form['location'].strip()
        irrigation = request.form['irrigation']
        soil_type = request.form['soil_type']
        season = request.form['season']

        conn = get_db()
        conn.execute('''
            INSERT INTO fields (
                user_id, field_name, crop_name, variety, field_size_acres,
                growth_stage, sowing_date, location, irrigation, soil_type, season, is_primary
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
        ''', (user_id, field_name, crop_name, variety, field_size_acres, growth_stage, sowing_date, location, irrigation, soil_type, season))
        conn.commit()
        conn.close()

        flash('New field added successfully!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('edit_field.html', action='add')

@app.route('/field/edit/<int:field_id>', methods=['GET', 'POST'])
@login_required
def edit_field(field_id):
    user_id = session['user_id']
    conn = get_db()
    field = conn.execute('SELECT * FROM fields WHERE id = ? AND user_id = ?', (field_id, user_id)).fetchone()

    if not field:
        conn.close()
        flash('Field not found', 'danger')
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        field_name = request.form['field_name'].strip()
        crop_name = request.form['crop_name'].strip()
        variety = request.form['variety'].strip()
        field_size_acres = float(request.form['field_size_acres'])
        growth_stage = request.form['growth_stage']
        sowing_date = request.form['sowing_date']
        location = request.form['location'].strip()
        irrigation = request.form['irrigation']
        soil_type = request.form['soil_type']
        season = request.form['season']

        conn.execute('''
            UPDATE fields SET
                field_name = ?, crop_name = ?, variety = ?, field_size_acres = ?,
                growth_stage = ?, sowing_date = ?, location = ?, irrigation = ?,
                soil_type = ?, season = ?
            WHERE id = ? AND user_id = ?
        ''', (field_name, crop_name, variety, field_size_acres, growth_stage, sowing_date, location, irrigation, soil_type, season, field_id, user_id))
        conn.commit()
        conn.close()

        flash('Crop and field details updated successfully!', 'success')
        return redirect(url_for('dashboard', field_id=field_id))

    conn.close()
    return render_template('edit_field.html', action='edit', field=dict(field))

@app.route('/scan', methods=['POST'])
@login_required
def upload_scan():
    user_id = session['user_id']
    field_id = request.form.get('field_id', type=int)

    if 'crop_image' not in request.files:
        flash('No file attached', 'warning')
        return redirect(url_for('dashboard'))

    file = request.files['crop_image']
    if file.filename == '':
        flash('No image selected', 'warning')
        return redirect(url_for('dashboard'))

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Unique filename prefix
        saved_filename = f"scan_{user_id}_{os.urandom(4).hex()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], saved_filename)
        file.save(filepath)

        rel_image_path = f"uploads/{saved_filename}"

        # Fetch field details
        conn = get_db()
        field = conn.execute('SELECT * FROM fields WHERE id = ?', (field_id,)).fetchone()
        crop_name = field['crop_name'] if field else 'Rice'
        variety = field['variety'] if field else 'BPT-5204'

        # Analyze using AI Service
        ai_result = AIService.analyze_crop_image(rel_image_path, crop_name=crop_name, variety=variety)

        # Save scan result in SQLite DB
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO field_scans (
                field_id, user_id, image_path, issue_name, disease_probability,
                health_score, ai_confidence, risk_level, diagnosis_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            field_id or 1, user_id, rel_image_path, ai_result['issue_name'],
            ai_result['disease_probability'], ai_result['health_score'],
            ai_result['ai_confidence'], ai_result['risk_level'], json.dumps(ai_result)
        ))
        scan_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return redirect(url_for('view_analysis', scan_id=scan_id))
    else:
        flash('Invalid file format. Please upload PNG, JPG, or WEBP images.', 'danger')
        return redirect(url_for('dashboard'))

@app.route('/analysis/<int:scan_id>')
@login_required
def view_analysis(scan_id):
    user_id = session['user_id']
    conn = get_db()
    scan = conn.execute('SELECT * FROM field_scans WHERE id = ?', (scan_id,)).fetchone()
    
    if not scan:
        conn.close()
        flash('Scan analysis not found', 'danger')
        return redirect(url_for('dashboard'))

    scan_dict = dict(scan)
    diagnosis = json.loads(scan_dict['diagnosis_json'])
    field = conn.execute('SELECT * FROM fields WHERE id = ?', (scan_dict['field_id'],)).fetchone()
    
    # Check if expert request already submitted for this scan
    expert_req = conn.execute('SELECT * FROM expert_requests WHERE scan_id = ?', (scan_id,)).fetchone()

    conn.close()
    return render_template('analysis.html', scan=scan_dict, diagnosis=diagnosis, field=dict(field) if field else None, expert_req=dict(expert_req) if expert_req else None)

@app.route('/action-plan/<int:alert_id>')
@login_required
def view_action_plan(alert_id):
    conn = get_db()
    alert = conn.execute('SELECT * FROM alerts WHERE id = ?', (alert_id,)).fetchone()
    conn.close()

    if not alert:
        flash('Alert not found', 'danger')
        return redirect(url_for('dashboard'))

    alert_dict = dict(alert)
    action_plan = json.loads(alert_dict['action_plan_json'])

    return render_template('action_plan.html', alert=alert_dict, action_plan=action_plan)

@app.route('/markets')
@login_required
def markets_page():
    user_id = session['user_id']
    conn = get_db()
    field = conn.execute('SELECT * FROM fields WHERE user_id = ? AND is_primary = 1', (user_id,)).fetchone()
    crop_name = field['crop_name'] if field else 'Rice'
    conn.close()

    produce_qty = request.args.get('produce', default=50, type=int)
    market_prices = MarketService.get_market_prices(crop_name)
    best_market = max(market_prices, key=lambda x: x['price_per_quintal']) if market_prices else None
    livelihood = MarketService.calculate_livelihood_delta(crop_name=crop_name, produce_quintals=produce_qty, base_market_name="Vijayawada")

    return render_template(
        'markets.html',
        crop_name=crop_name,
        market_prices=market_prices,
        best_market=best_market,
        livelihood=livelihood,
        produce_qty=produce_qty
    )

@app.route('/voice-ai', methods=['POST'])
@login_required
def voice_ai():
    data = request.get_json() or {}
    voice_text = data.get('text', '').strip()
    lang = data.get('lang', 'te')

    if not voice_text:
        return jsonify({'error': 'Empty voice input'}), 400

    ai_response = AIService.process_voice_query(voice_text, lang=lang)
    return jsonify(ai_response)

@app.route('/expert-request/<int:scan_id>', methods=['POST'])
@login_required
def request_expert_review(scan_id):
    user_id = session['user_id']
    farmer_notes = request.form.get('farmer_notes', '').strip()
    
    conn = get_db()
    scan = conn.execute('SELECT * FROM field_scans WHERE id = ?', (scan_id,)).fetchone()
    if scan:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO expert_requests (scan_id, field_id, user_id, farmer_notes, status)
            VALUES (?, ?, ?, ?, 'Pending')
        ''', (scan_id, scan['field_id'], user_id, farmer_notes))
        conn.commit()
        flash('Expert review request submitted successfully! An agronomist will review your field signals.', 'success')
    else:
        flash('Scan record not found.', 'danger')
    conn.close()

    return redirect(url_for('view_analysis', scan_id=scan_id))

@app.route('/expert/dashboard')
@login_required
def expert_dashboard():
    user = get_current_user()
    if user['role'] != 'expert':
        flash('Access restricted to Agricultural Experts.', 'warning')
        return redirect(url_for('dashboard'))

    conn = get_db()
    requests_rows = conn.execute('''
        SELECT er.*, u.name as farmer_name, f.crop_name, f.variety, f.location, fs.image_path, fs.issue_name, fs.risk_level, fs.ai_confidence
        FROM expert_requests er
        JOIN users u ON er.user_id = u.id
        JOIN fields f ON er.field_id = f.id
        LEFT JOIN field_scans fs ON er.scan_id = fs.id
        ORDER BY er.id DESC
    ''').fetchall()
    conn.close()

    requests_list = [dict(r) for r in requests_rows]
    return render_template('expert_dashboard.html', requests=requests_list, user=user)

@app.route('/expert/respond/<int:request_id>', methods=['POST'])
@login_required
def expert_respond(request_id):
    user = get_current_user()
    if user['role'] != 'expert':
        flash('Unauthorized action.', 'danger')
        return redirect(url_for('dashboard'))

    response_text = request.form.get('expert_response', '').strip()
    if response_text:
        conn = get_db()
        conn.execute('''
            UPDATE expert_requests SET
                expert_response = ?, status = 'Completed', expert_name = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (response_text, user['name'], request_id))
        conn.commit()
        conn.close()
        flash('Expert guidance sent to farmer.', 'success')

    return redirect(url_for('expert_dashboard'))

@app.context_processor
def inject_user_and_lang():
    return dict(
        current_user=get_current_user(),
        current_lang=session.get('user_lang', 'te')
    )

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
