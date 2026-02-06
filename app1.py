from flask import Flask, render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__, template_folder='template')#find the current object
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'#database maked
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False#to avoid warning
db = SQLAlchemy(app)#initialize the database app points to  db
app.app_context().push()#to avoid runtime error

class Employee(db.Model):#create a table
    sno = db.Column(db.Integer, primary_key=True)#primary key
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(500), nullable=False, unique=True)


@app.route("/",methods=['GET','POST'])
def home():#homepage
    if request.method=='POST':
        name = request.form['name']
        email = request.form['email']
    # Check if employee with this email already exists
        existing_employee = Employee.query.filter_by(email=email).first()
        if not existing_employee:
            employee=Employee(name=name, email=email)
            db.session.add(employee)
            db.session.commit()
    allemployee=Employee.query.all()
    return render_template("index.html", allemployee=allemployee)
    #return "<p>tis is about honepage !</p>"
@app.route("/about")
def about():#this is about my about
    return render_template("about.html")
    #return "<p>this is about page!</p>"
@app.route("/delete/<int:sno>")
def delete(sno):
    employee = Employee.query.filter_by(sno=sno).first()
    db.session.delete(employee)
    db.session.commit()
    return redirect("/")
@app.route("/update/<int:sno>", methods=['GET', 'POST'])
def update(sno):
    if request.method == 'POST':
        name= request.form['name']
        email = request.form['email']
        employee = Employee.query.filter_by(sno=sno).first()
        employee.name = name
        employee.email = email
        db.session.commit()
        return redirect("/")
    employee = Employee.query.filter_by(sno=sno).first()
    return render_template("update.html", employee=employee)
           
if __name__ == "__main__":
    app.run(debug=True)#error will show in the browser no need to check the terminalpython
