
# Simple Task Manager App using IBM App ID

This project demonstrates how to build a simple Task Manager web app with Single Sign-On (SSO) using IBM Cloud App ID and Flask. Users can log in securely, view, add, and delete tasks. The app features a modern UI with a background image and IBM logo.

## Features
- 🔑 IBM App ID-based SSO (OAuth 2.0 + OpenID Connect)
- 👤 Fetches user profile using access token
- 📝 Task Manager: Add, view, and delete tasks (in-memory, per session)
- 🎨 Modern UI with background image and IBM logo
- 🔄 Login and Logout functionality
- 📁 .env file for secure credentials
- 🌟 Minimal, clean frontend using Jinja templates

## Project Structure
├── app.py               # Main Flask application
├── .env                 # Environment variables (client ID, secret, etc.)
├── templates/
│    └── home.html       # Task manager page after login
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation

## Setup Instructions
1. 🔐 Create an IBM App ID Instance
	- Go to IBM Cloud.
	- Create a new App ID instance.
	- Navigate to: Manage Authentication > Authentication Settings
	- Add your callback URL: `http://localhost:5000/callback`

2. 🔑 Get OIDC Configuration
	- Go to your instance’s Overview section and find:
	  - Client ID
	  - Client Secret
	  - Discovery URL (looks like: `https://<region>.appid.cloud.ibm.com/oauth/v4/<tenant-id>/.well-known/openid-configuration`)

3. 🖥️ Clone & Run Locally
	- `git clone https://github.com/your-username/ibm-app-id-flask-sso.git`
	- `cd ibm-app-id-flask-sso`

4. 📦 Install Dependencies
	- Make sure you have Python 3.7+ installed.
	- `pip install -r requirements.txt`

5. 🧪 Setup Environment Variables<br/>
Create a .env file in the root directory:<br/>
CLIENT_ID=your-client-id<br/>
CLIENT_SECRET=your-client-secret<br/>
REDIRECT_URI=http://localhost:5000/callback<br/>
DISCOVERY_URL=https://<region>.appid.cloud.ibm.com/oauth/v4/<tenant-id>/.well-known/openid-configuration<br/>

6. ▶️ Run the Flask App<br/>
python app.py<br/>
Visit: http://localhost:5000<br/>

## Code Overview

Login Flow:<br/>
Redirects to IBM App ID login page via authorization_endpoint.<br/>
On successful login, IBM redirects back to /callback.<br/>
Flask exchanges the code for an access token.<br/>
Uses token to fetch user profile from userinfo_endpoint.<br/>

Templates:<br/>
home.html displays user's name and email once logged in.<br/>

## Security Notes
Keep .env out of version control (.gitignore it).<br/>
Never expose your CLIENT_SECRET in frontend code or public repos.<br/>
For production, use HTTPS and set a static secret key (app.secret_key).<br/>

## Deployment Options
You can deploy this project on platforms like:<br/>

Platform	Supports Python	Notes<br/>
Render	✅	Easy setup, great for Flask apps<br/>
Railway	✅	Fast deployment, GitHub integration<br/>
Heroku	✅	Legacy option, still widely used<br/>
IBM Cloud Code Engine	✅	Ideal for IBM-native deployments<br/>
Fly.io	✅	Global app deployment with private services<br/>

## Learn More
📚 IBM App ID Docs<br/>
🔒 OpenID Connect<br/>
🐍 Flask Official Docs<br/>

## Contributing
Pull requests and feedback are welcome!<br/>
Feel free to fork the project and submit improvements.<br/>

