from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.fields.simple import PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length


class MyForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email(message= "That ain't correct!")])
    password = PasswordField(label="Password", validators=[DataRequired(), Length(min= 8,
                                                                                  max= 10)])
    submit = SubmitField(label="Submit", validators=[DataRequired()])

app = Flask(__name__)

#WE INITIALIZED BOOTSTRAP-FLASK
app.secret_key = "some secret string"


@app.route("/")
def home():
    return render_template('index.html')

@app.route("/login", methods=["GET", "POST"])
def login():
    login_form = MyForm()
    #login_form.validate_on_submit means the request method is post, not get(get is when the form is just being rendered)
    #so if the user has submitted data, the method changes to POST. if the method is post (which we say: login_form.validate_on_submit)
    #then we can get hold of the field(email, password or whatever) data we want by: form_obj.form_field.data
    if login_form.validate_on_submit():
        if login_form.email.data == "admin@email.com" and login_form.password.data == "12345678":
            return render_template("success.html")
        else:
            return render_template("denied.html")
    return render_template("login.html", form= login_form)


if __name__ == '__main__':
    app.run(debug=True)
