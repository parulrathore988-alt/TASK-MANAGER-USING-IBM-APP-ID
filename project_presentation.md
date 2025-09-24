---
title: Simple Task Manager App using IBM App ID
---

# Introduction
- Simple Task Manager web app
- Built with Flask and IBM Cloud App ID
- Secure Single Sign-On (SSO) using OpenID Connect

---
# Objective
- Demonstrate IBM App ID SSO integration in a Flask app
- Provide a user-friendly task manager
- Ensure secure authentication and session management

---
# Problem Statement
- Many web apps need secure authentication and user management
- Manual login systems are error-prone and less secure
- Need for easy integration of enterprise-grade SSO

---
# Technologies Used
- **Flask** (Python web framework)
- **IBM Cloud App ID** (SSO, OAuth 2.0, OpenID Connect)
- **Jinja2** (HTML templating)
- **HTML/CSS** (UI design)
- **Requests** (HTTP requests)
- **dotenv** (Environment variable management)

---
# Implementation Overview
- IBM App ID instance created on IBM Cloud
- App registered with callback URL
- OIDC config used for endpoints
- .env file for credentials
- Flask routes for login, callback, logout, and task management

---
# Key Features
- IBM App ID SSO login/logout
- Fetch user profile securely
- Add, view, and delete tasks (in-memory)
- Modern UI: background image, IBM logo
- Secure credential management

---
# Code Flow
1. User visits home page
2. Clicks "Login with IBM App ID"
3. Redirected to IBM App ID login
4. On success, redirected to `/callback`
5. Flask exchanges code for access token
6. User info fetched and session started
7. Task manager UI shown (add/view/delete tasks)

---
# Security Notes
- Credentials stored in `.env` (not in repo)
- Session secret key used
- HTTPS recommended for production

---
# Deployment Options
- Render, Railway, Heroku, IBM Cloud Code Engine, Fly.io

---
# Screenshots
- Home page (non-logged-in): Task manager intro, login button, background image
- Home page (logged-in): IBM logo, user info, task manager UI

---
# Useful Links
- [IBM App ID Docs](https://cloud.ibm.com/docs/appid)
- [OpenID Connect](https://openid.net/connect/)
- [Flask Official Docs](https://flask.palletsprojects.com/)

---
# Contributing
- Pull requests and feedback are welcome!
- Fork the project and submit improvements.
