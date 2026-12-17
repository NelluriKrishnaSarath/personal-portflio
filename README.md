# Django portfolio with WhatsApp
Extract to a fresh folder. In PowerShell, open the folder containing manage.py and run each command.

    python -m pip install -r requirements.txt
    python setup_whatsapp.py
    python manage.py migrate
    python manage.py runserver

Enter a WhatsApp number including country code and confirm with y. For India use 91 and the ten digits. The destination is visible to visitors. Use a public business number if preferred. Repeat setup and restart to change it. On a server, WHATSAPP_NUMBER (digits only) overrides the local .whatsapp file.

Open http://127.0.0.1:8000/#contact and test from a different WhatsApp account. Enter a name and message. Continue to WhatsApp opens a draft. Confirm the recipient and press Send in WhatsApp. The link includes the draft text, so avoid sensitive information. No automatic sending, email or database storage of new drafts. Existing messages remain in the old project database. Keep the old folder for those records.

Run python manage.py test to check form validation and link generation. Edit home/templates/index.html for profile information, home/views.py for project descriptions and home/static/style.css for styling. This project uses local development settings.
