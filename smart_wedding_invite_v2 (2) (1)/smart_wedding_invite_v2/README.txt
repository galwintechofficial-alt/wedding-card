# Smart Wedding Invitation – Live + UPI Gift

Steps (local):

1. Create virtualenv
2. Install requirements: `pip install -r requirements.txt`
3. Change `HOST_UPI_ID` and names in `app.py`
4. Run: `python app.py`
5. Open: http://127.0.0.1:5000

For Heroku:

1. Install Heroku CLI and login
2. `heroku create`
3. `git init`, `git add .`, `git commit -m "init"`
4. `git push heroku main` (or `master`)
5. Set `BASE_URL` config var in Heroku dashboard to your app URL
6. Open the URL, print/download invitation page QR

For Render or PythonAnywhere you can use the same code and requirements.
