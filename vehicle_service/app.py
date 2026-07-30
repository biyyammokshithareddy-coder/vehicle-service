from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# MySQL connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:%40Preethi33@localhost/vehicle_service'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    vehicle_number = db.Column(db.String(50))
    service_type = db.Column(db.String(50))
    service_date = db.Column(db.String(20))


@app.route('/')
def index():
    return render_template('index.html')

# Form submission
@app.route('/book', methods=['POST'])
def book():
    name = request.form['name']
    vehicle = request.form['vehicle']
    service = request.form['service']
    date = request.form['date']

    new_booking = Booking(
        name=name,
        vehicle_number=vehicle,
        service_type=service,
        service_date=date
    )

    db.session.add(new_booking)
    db.session.commit()

    return redirect('/')

# Run app
if __name__ == '__main__':
    app.run(debug=True)