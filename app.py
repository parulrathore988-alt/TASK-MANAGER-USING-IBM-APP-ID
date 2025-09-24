import os
import requests
from flask import Flask, redirect, request, session, url_for, render_template
from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI")
DISCOVERY_URL = os.getenv("DISCOVERY_URL")


# Fetch OIDC Configuration with error handling
oidc_response = requests.get(DISCOVERY_URL)
try:
    oidc_config = oidc_response.json()
    print("OIDC config response:", oidc_config)  # Debug print
    AUTH_URL = oidc_config["authorization_endpoint"]
    TOKEN_URL = oidc_config["token_endpoint"]
    USERINFO_URL = oidc_config["userinfo_endpoint"]
except Exception as e:
    print("Error fetching OIDC config:", e)
    print("Raw response text:", oidc_response.text)
    raise



# In-memory task storage (per session)
def get_tasks():
    return session.setdefault('tasks', [])

@app.route('/', methods=['GET', 'POST'])
def home():
    if 'user' in session:
        tasks = get_tasks()
        if request.method == 'POST':
            new_task = request.form.get('task')
            if new_task:
                tasks.append(new_task)
                session['tasks'] = tasks
        return render_template("home.html", user=session['user'], tasks=tasks)
    # Simple Task Manager UI for non-logged-in users
    return '''
    <html>
    <head>
        <title>Simple Task Manager</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                background: url('https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1500&q=80') no-repeat center center fixed; 
                background-size: cover;
            }
            .container { max-width: 400px; margin: 60px auto; background: rgba(255,255,255,0.95); padding: 30px; border-radius: 8px; box-shadow: 0 2px 8px #ccc; }
            h2 { text-align: center; color: #333; }
            ul { padding-left: 20px; }
            .login-btn { display: block; width: 100%; margin-top: 30px; padding: 10px; background: #0072c3; color: #fff; border: none; border-radius: 4px; font-size: 16px; text-align: center; text-decoration: none; }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Simple Task Manager</h2>
            <ul>
                <li>View tasks</li>
                <li>Add tasks</li>
                <li>Delete tasks</li>
            </ul>
            <a href="/login" class="login-btn">Login with IBM App ID</a>
        </div>
    </body>
    </html>
    '''

@app.route('/delete_task/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    if 'user' in session:
        tasks = get_tasks()
        if 0 <= task_id < len(tasks):
            tasks.pop(task_id)
            session['tasks'] = tasks
    return redirect(url_for('home'))

@app.route('/login')
def login():
    params = {
        "client_id": CLIENT_ID,
        "response_type": "code",
        "redirect_uri": REDIRECT_URI,
        "scope": "openid profile"
    }
    return redirect(f"{AUTH_URL}?{urlencode(params)}")

@app.route('/callback')
def callback():
    code = request.args.get("code")
    if not code:
        return "Authorization failed.", 400

    # Exchange code for access token
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    }

    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    token_response = requests.post(TOKEN_URL, data=data, headers=headers)
    token_json = token_response.json()
    access_token = token_json.get("access_token")

    # Get user info
    userinfo_response = requests.get(USERINFO_URL, headers={"Authorization": f"Bearer {access_token}"})
    session['user'] = userinfo_response.json()

    return redirect(url_for("home"))

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
