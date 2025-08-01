from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from model import predict_category  # Import ML function


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'your-secret-key-here'
db = SQLAlchemy(app)

# Database Model
class Complaint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    complaint = db.Column(db.String(500), nullable=False)
    category = db.Column(db.String(50))
    status = db.Column(db.String(20), default='Pending')
    created_at = db.Column(db.DateTime, server_default=db.func.now())

# Create tables
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        complaint_text = request.form['complaint']
        
        # Get predicted category
        category = predict_category(complaint_text)
        
        # Save to database
        new_complaint = Complaint(
            name=name,
            email=email,
            complaint=complaint_text,
            category=category
        )
        db.session.add(new_complaint)
        db.session.commit()
        
        flash('Complaint submitted successfully!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('submit.html')

@app.route('/dashboard')
def dashboard():
    complaints = Complaint.query.all()
    return render_template('dashboard.html', complaints=complaints)


if __name__ == '__main__':
    app.run(debug=True)