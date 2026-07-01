from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)

# Configure the SQLite database and Upload Folder
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///healthcare_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Limit upload size to 16MB

# Ensure upload directory exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

db = SQLAlchemy(app)

# Database Model - Healthcare Incident Tracker
class HealthcareIncident(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(500), nullable=False)
    address = db.Column(db.String(255))
    city = db.Column(db.String(100))
    province = db.Column(db.String(100))
    postal_code = db.Column(db.String(20))
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    # image_path = db.Column(db.String(255), nullable=True) # Commented out as requested
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "address": self.address,
            "city": self.city,
            "province": self.province,
            "postal_code": self.postal_code,
            "latitude": self.latitude,
            "longitude": self.longitude,
            # "image_path": self.image_path, # Commented out as requested
            "timestamp": self.timestamp.isoformat()
        }

# Create the database tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    incidents = HealthcareIncident.query.order_by(HealthcareIncident.timestamp.desc()).all()
    return render_template('index.html', incidents=incidents)

@app.route('/api/incidents')
def get_incidents():
    incidents = HealthcareIncident.query.all()
    return jsonify([i.to_dict() for i in incidents])

@app.route('/add', methods=['POST'])
def add_incident():
    description = request.form.get('description')
    address = request.form.get('address')
    city = request.form.get('city')
    province = request.form.get('province')
    postal_code = request.form.get('postal_code')
    
    try:
        lat = float(request.form.get('latitude'))
        lng = float(request.form.get('longitude'))
    except (TypeError, ValueError):
        return redirect(url_for('index'))
    
    # image_path = None
    # if 'image' in request.files:
    #     file = request.files['image']
    #     if file.filename != '':
    #         img_filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{file.filename}"
    #         file.save(os.path.join(app.config['UPLOAD_FOLDER'], img_filename))
    #         image_path = f"/static/uploads/{img_filename}"

    new_incident = HealthcareIncident(
        description=description, 
        address=address,
        city=city,
        province=province,
        postal_code=postal_code,
        latitude=lat,
        longitude=lng,
        # image_path=image_path # Commented out as requested
    )
    db.session.add(new_incident)
    db.session.commit()
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)
