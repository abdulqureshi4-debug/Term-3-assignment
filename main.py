from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_cors import CORS
import user_management as dbHandler
import re
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_urlsafe(32)
CORS(app)

@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response

@app.route("/")
@app.route("/index.html")
def home():
    if 'username' in session:
        return redirect(url_for('success'))
    return render_template("index.html", msg=request.args.get('msg', ''))

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()
    
    # Input validation
    username = re.sub(r'[^a-zA-Z0-9_]', '', username)
    
    if not username or not password:
        return render_template("index.html", msg="Please fill all fields")
    
    if dbHandler.retrieveUsers(username, password):
        session['username'] = username
        session.permanent = True
        print(f"✅ User logged in: {username}")  # Debug
        return redirect(url_for('success'))
    
    return render_template("index.html", msg="Invalid credentials")

@app.route("/signup.html", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        dob = request.form.get("dob", "").strip()
        
        # Clean input
        username = re.sub(r'[^a-zA-Z0-9_]', '', username)
        
        if len(username) < 3:
            return render_template("signup.html", msg="Username must be at least 3 characters")
        
        if len(password) < 8:
            return render_template("signup.html", msg="Password must be at least 8 characters")
        
        if dbHandler.insertUser(username, password, dob):
            print(f"✅ User created: {username}")  # Debug
            return render_template("index.html", msg="Account created! Please login")
        else:
            return render_template("signup.html", msg="Username already exists")
    
    return render_template("signup.html")

@app.route("/success.html", methods=["GET", "POST"])
def success():
    if 'username' not in session:
        return redirect(url_for('home'))
    
    if request.method == "POST":
        feedback_text = request.form.get("feedback", "").strip()
        if feedback_text:
            dbHandler.insertFeedback(feedback_text, session['username'])
            flash("Feedback submitted successfully!")
            print(f"✅ Feedback submitted by: {session['username']}")  # Debug
        return redirect(url_for('success'))
    
    feedbacks = dbHandler.listFeedback()
    print(f"📋 Feedbacks to display: {len(feedbacks)}")  # Debug
    
    state = True
    return render_template("success.html", 
                         value=session['username'], 
                         state=state, 
                         feedbacks=feedbacks)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_cors import CORS
import user_management as dbHandler
import re
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_urlsafe(32)
CORS(app)

@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response

@app.route("/")
@app.route("/index.html")
def home():
    if 'username' in session:
        return redirect(url_for('success'))
    return render_template("index.html", msg=request.args.get('msg', ''))

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()
    
    # Input validation
    username = re.sub(r'[^a-zA-Z0-9_]', '', username)
    
    if not username or not password:
        return render_template("index.html", msg="Please fill all fields")
    
    if dbHandler.retrieveUsers(username, password):
        session['username'] = username
        session.permanent = True
        print(f"✅ User logged in: {username}")  # Debug
        return redirect(url_for('success'))
    
    return render_template("index.html", msg="Invalid credentials")

@app.route("/signup.html", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        dob = request.form.get("dob", "").strip()
        
        # Clean input
        username = re.sub(r'[^a-zA-Z0-9_]', '', username)
        
        if len(username) < 3:
            return render_template("signup.html", msg="Username must be at least 3 characters")
        
        if len(password) < 8:
            return render_template("signup.html", msg="Password must be at least 8 characters")
        
        if dbHandler.insertUser(username, password, dob):
            print(f"✅ User created: {username}")  # Debug
            return render_template("index.html", msg="Account created! Please login")
        else:
            return render_template("signup.html", msg="Username already exists")
    
    return render_template("signup.html")

@app.route("/success.html", methods=["GET", "POST"])
def success():
    if 'username' not in session:
        return redirect(url_for('home'))
    
    if request.method == "POST":
        feedback_text = request.form.get("feedback", "").strip()
        if feedback_text:
            dbHandler.insertFeedback(feedback_text, session['username'])
            flash("Feedback submitted successfully!")
            print(f"✅ Feedback submitted by: {session['username']}")  # Debug
        return redirect(url_for('success'))
    
    feedbacks = dbHandler.listFeedback()
    print(f"📋 Feedbacks to display: {len(feedbacks)}")  # Debug
    
    state = True
    return render_template("success.html", 
                         value=session['username'], 
                         state=state, 
                         feedbacks=feedbacks)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)