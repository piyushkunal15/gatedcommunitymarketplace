# Gated Community Marketplace

A minimal Django web app: residents sign up with a community invite code,
browse listings from their own community, post items for sale, and use
**Express Interest** to reveal a seller's flat number (instead of showing
contact info to everyone).

## Setup on your Mac (Terminal, no IDE needed)

Open the **Terminal** app (Cmd+Space, type "Terminal", hit Enter).

1. **Unzip the project** (if you downloaded it as a zip) and move into it:
   ```
   cd ~/Downloads
   unzip gatedmarket.zip
   cd gatedmarket
   ```

2. **Create a virtual environment** (keeps this project's packages separate from the rest of your Mac):
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```
   Your terminal prompt should now start with `(venv)`.

3. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

4. **Set up the database** (creates all the tables):
   ```
   python manage.py migrate
   ```

5. **Create an admin account** (so you can access the admin panel):
   ```
   python manage.py createsuperuser
   ```
   Follow the prompts (username, email optional, password).

6. **Create your first community + invite code:**
   ```
   python manage.py create_community "Green Valley Apartments" GV2026
   ```
   Residents will use `GV2026` as the invite code when signing up. Create as many communities as you like this way.

7. **Run the app:**
   ```
   python manage.py runserver
   ```

8. **Open it in your browser:**
   - Marketplace: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/ (log in with the superuser you created)

## Trying it out

- Go to http://127.0.0.1:8000/signup/, enter invite code `GV2026`, and create a resident account.
- Post a listing, then log in as a second resident (different username) to test "Express Interest" — it should reveal the flat number only after clicking that button.
- As the seller, view your listing to see who has expressed interest.
- Use the admin panel to add more communities, remove bad listings, or manage residents.

## Next steps (when you're ready to grow this)

- Swap SQLite for Postgres (easy — just change `DATABASES` in `gatedmarket/settings.py`).
- Deploy to a free host like Render or PythonAnywhere.
- Add photo uploads to a cloud storage bucket instead of local disk.
- Add email/SMS notification when someone expresses interest.

## Stopping the server

Press `Ctrl+C` in the terminal. To leave the virtual environment: `deactivate`.
