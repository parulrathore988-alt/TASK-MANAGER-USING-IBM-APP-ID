# IBM App ID SSO Task Manager with Flask

## Overview
This project is a simple Task Manager web app built with Flask and IBM Cloud App ID for Single Sign-On (SSO). Users can securely log in, view, add, and delete tasks. The app features a modern UI with a background image and IBM logo.

## Features
- IBM App ID-based SSO (OAuth 2.0 + OpenID Connect)
- Fetches user profile using access token
- Task Manager: Add, view, and delete tasks (in-memory, per session)
- Modern UI with background image and IBM logo
- Login and Logout functionality
- .env file for secure credentials
- Minimal, clean frontend using Jinja templates

## Setup Instructions
1. Create an IBM App ID Instance
   - Go to IBM Cloud.
   - Create a new App ID instance.
   - Navigate to: Manage Authentication > Authentication Settings
   - Add your callback URL: `http://localhost:5000/callback`

2. Get OIDC Configuration
   - Go to your instance’s Overview section and find:
     - Client ID
     - Client Secret
     - Discovery URL (looks like: `https://<region>.appid.cloud.ibm.com/oauth/v4/<tenant-id>/.well-known/openid-configuration`)

3. Clone & Run Locally
   - `git clone <repo-url>`
   - `cd <repo-folder>`

4. Install Dependencies
   - Make sure you have Python 3.7+ installed.
   - `pip install -r requirements.txt`

5. Setup Environment Variables
   - Create a `.env` file in the root directory:
     - CLIENT_ID=your-client-id
     - CLIENT_SECRET=your-client-secret
     - REDIRECT_URI=http://localhost:5000/callback
     - DISCOVERY_URL=https://<region>.appid.cloud.ibm.com/oauth/v4/<tenant-id>/.well-known/openid-configuration

6. Run the Flask App
   - `python app.py`
   - Visit: [http://localhost:5000](http://localhost:5000)

## Code Flow
- Redirects to IBM App ID login page via `authorization_endpoint`.
- On successful login, IBM redirects back to `/callback`.
- Flask exchanges the code for an access token.
- Uses token to fetch user profile from `userinfo_endpoint`.
- After login, users see a task manager page with:
  - IBM logo and background image
  - Add new tasks
  - View current tasks
  - Delete tasks

## Security Notes
- Keep `.env` out of version control (`.gitignore` it).
- Never expose your CLIENT_SECRET in frontend code or public repos.
- For production, use HTTPS and set a static secret key (`app.secret_key`).

## Deployment Options
- Render
- Railway
- Heroku
- IBM Cloud Code Engine
- Fly.io

## Screenshots
- Home page (non-logged-in): Task manager intro, login button, background image
- Home page (logged-in): IBM logo, user info, task manager UI

## Useful Links
- [IBM App ID Docs](https://cloud.ibm.com/docs/appid)
- [OpenID Connect](https://openid.net/connect/)
- [Flask Official Docs](https://flask.palletsprojects.com/)

## Contributing
Pull requests and feedback are welcome!
Feel free to fork the project and submit improvements.
