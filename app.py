from flask import Flask, render_template, url_for, request, redirect
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_un.db'
app.config['SECRET_KEY'] = f"wfhwe8rtu34834534u53905u394u530"

db = SQLAlchemy(app)


class Master(db.Model):
    __tablename__ = 'masters'
    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(100), unique=True, nullable=False)


class Mentor(db.Model):
    __tablename__ = 'mentors'
    id = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(50), nullable=False)
    lastname = db.Column(db.String(50), nullable=False)
    master_id = db.Column(db.Integer, db.ForeignKey('masters.id'), nullable=False)


class Group(db.Model):
    __tablename__ = 'groups'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50), unique=True, nullable=False)
    mentor_id = db.Column(db.Integer, db.ForeignKey('mentors.id'))


@app.route('/', methods=['GET'])
def index():
    masters = Master.query.all()
    return render_template('index.html', masters=masters)

@app.route('/mentorlar')
def mentor_list():
    mentors = Mentor.query.all()
    return render_template('mentor_list.html', mentors=mentors)

@app.route('/guruhlar')
def group_list():
    groups = Group.query.all()
    return render_template('group_list.html', groups=groups)


@app.route('/master_add', methods=['GET', 'POST'])
def master_add():
    if request.method == 'POST':
        subject = request.form['subject']
        mas = Master(subject=subject)
        db.session.add(mas)
        db.session.commit()
        return redirect(url_for('index'))


    return render_template('master_add.html')

if __name__ == '__main__': 
    with app.app_context():
        db.create_all()
    app.run(debug=True)