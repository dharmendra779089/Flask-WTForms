# Import the core Flask class for the application and render_template function to display HTML files
from flask import Flask, render_template
# Import FlaskForm from flask_wtf which wraps WTForms and automatically adds CSRF protection
from flask_wtf import FlaskForm
# Import field types from wtforms to create corresponding inputs (text input, password input, and submit button)
from wtforms import StringField, PasswordField, SubmitField
# Import validators from wtforms to enforce input rules (DataRequired ensures the fields are not left empty)
from wtforms.validators import DataRequired, Email, Length  # pip install email-validator
# Import Bootstrap5 from flask_bootstrap to enable Bootstrap 5 styling integration in templates
from flask_bootstrap import Bootstrap5  # pip install bootstrap-flask

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''


# Define the LoginForm class inheriting from FlaskForm to specify the structure of our login form
class LoginForm(FlaskForm):
    # Define an email input field with label 'Email' and a validator ensuring it cannot be empty
    email = StringField('Email', validators=[DataRequired()])
    # Define a password input field with label 'Password' which masks characters, requiring input
    password = PasswordField('Password', validators=[DataRequired()])
    # Define the form submit button with the label 'Log In'
    submit = SubmitField(label="Log In")


# Initialize the Flask application instance, setting the root path of the application
app = Flask(__name__)
# Set a secret key configuration for the Flask app to secure session cookies and sign CSRF tokens
app.secret_key = "any-string-you-want-just-keep-it-secret"
# Initialize the Bootstrap5 extension passing the Flask application instance to load CSS/JS dependencies
bootstrap = Bootstrap5(app)

# Map the root URL ("/") to the home view function, accepting GET requests by default
@app.route("/")
def home():
    # Render and return the home page template (index.html) to the client's browser
    return render_template('index.html')


# Map the "/login" URL to the login view function, allowing both GET (load page) and POST (submit form) requests
@app.route("/login", methods=["GET", "POST"])
def login():
    # Instantiate the LoginForm object containing our fields, CSRF tokens, and validation configurations
    login_form = LoginForm()
    # Check if the form is submitted via POST and passes all field validation checks successfully
    if login_form.validate_on_submit():
        # Check if the entered email matches the admin email and the password matches the admin password
        if login_form.email.data == "admin@email.com" and login_form.password.data == "12345678":
            # If credentials match, render the success page indicating access has been granted
            return render_template("success.html")
        else:
            # If credentials do not match, render the access denied template page
            return render_template("denied.html")
    # If request is GET or form validation fails, render the login page, passing the form instance to context
    return render_template("login.html", form=login_form)


# Check if this script is executed directly (not imported as a module) to start the local server
if __name__ == '__main__':
    # Run the Flask development server in debug mode (auto-reload on save) on port 5001
    app.run(debug=True, port=5001)
