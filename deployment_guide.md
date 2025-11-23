# Deployment Guide

## Part 1: Push to GitHub

Since I've already initialized the local git repository for you, you just need to create a repository on GitHub and push your code.

1.  **Create a New Repository on GitHub**
    - Go to [github.com/new](https://github.com/new).
    - Enter a repository name (e.g., `flight-booking-app`).
    - **Do not** check "Initialize this repository with a README" (we already have one).
    - Click **Create repository**.

2.  **Push Your Code**
    - Copy the commands under "…or push an existing repository from the command line". They will look like this:
      ```bash
      git remote add origin https://github.com/YOUR_USERNAME/flight-booking-app.git
      git branch -M main
      git push -u origin main
      ```
    - Run these commands in your terminal.

## Part 2: Deploy to Streamlit Cloud

1.  **Sign up / Log in**
    - Go to [share.streamlit.io](https://share.streamlit.io/).
    - Sign in with your GitHub account.

2.  **Deploy App**
    - Click **New app**.
    - Select your new repository (`flight-booking-app`).
    - Select the branch (`main`).
    - Select the main file path (`flight_app.py`).
    - Click **Deploy!**.

Your app will be live in a few minutes! 🚀
