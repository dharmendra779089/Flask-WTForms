# Flask-WTForms Secure Authentication Demo

A lightweight, secure Python web application built with **Flask**, **Flask-WTF**, **WTForms**, and **Bootstrap 5**. It showcases secure web form rendering, field validation, built-in CSRF (Cross-Site Request Forgery) protection, and template inheritance with Jinja2.

---

## 🚀 Features

- **Robust Form Validation**: Uses `Flask-WTF` and `WTForms` field validators (`DataRequired`) to validate forms prior to submission.
- **CSRF Protection**: Automatically handles CSRF tokens to safeguard the authentication endpoint.
- **Modern Styling**: Styled using **Bootstrap 5** integrated seamlessly via the `Bootstrap-Flask` library.
- **Jinja2 Template Inheritance**: Uses a master boilerplate template (`base.html`) for structural consistency across pages.
- **Authentication Routes**: Routes for index/landing, login validation, success landing (Access Granted), and fallback denial (Access Denied).

---

## 📁 Project Structure

```text
Flask-WTForms/
│
├── main.py                  # Core application entry point (contains routing, form models, and configurations)
├── requirements.txt         # List of required library dependencies
│
└── templates/               # Jinja2 template folder
    ├── base.html            # Master layout file loading Bootstrap CSS and defining layout blocks
    ├── index.html           # Landing/Home page
    ├── login.html           # Secure login page rendering the LoginForm
    ├── success.html         # Page shown on successful authentication
    └── denied.html          # Page shown on failed authentication
```

---

## 🛠️ Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/<your-username>/Flask-WTForms.git
   cd Flask-WTForms
   ```

2. **Set Up a Virtual Environment** (Recommended):
   - **Windows**:
     ```bash
     python -m venv venv
     .\venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**:
   ```bash
   python main.py
   ```

5. **Access the App**:
   Open your web browser and navigate to:
   [http://127.0.0.1:5001](http://127.0.0.1:5001)

---

## 🔑 Login Credentials

To successfully log in and access the "Top Secret" page, use the following credentials:

- **Email**: `admin@email.com`
- **Password**: `12345678`

Any other credentials will redirect to the **Access Denied** page.

---

## 📝 Dependencies

- **Flask**: Python WSGI micro-web framework.
- **Flask-WTF**: Flask integration for WTForms.
- **WTForms**: Form validation and rendering.
- **Bootstrap-Flask**: Bootstrap 5 helper macros for Jinja2 templates.
- **Werkzeug**: WSGI utility library.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
