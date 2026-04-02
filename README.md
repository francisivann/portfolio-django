# Francis Ivan Cornelia — Graphics & Photography Portfolio

A Django portfolio for a photographer and graphic designer.

## Design
- **Theme**: Light/white minimalist photography studio aesthetic
- **Accent**: Crimson red (#c0392b)
- **Fonts**: Fraunces (display serif) + Outfit (body) + Fira Code (labels)
- **Layout**: Top navbar, masonry project grid, card-based education, split contact
- **Completely different** from Chase (dark editorial/gold) and Jayson (dark tech/teal)

## Stack
Python / Django · SQLite · Bootstrap Icons · Google Fonts

## Quick Start
```bash
pip install -r requirements.txt
cp .env.example .env        # fill in your SMTP credentials
python manage.py migrate
python manage.py runserver
```

## Admin Panel
URL: http://127.0.0.1:8000/admin/
- Username: `admin`
- Password: `admin123`

## SMTP Email Setup (Contact Form)
Edit `.env`:
```
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-gmail@gmail.com
EMAIL_HOST_PASSWORD=your-16-char-app-password
CONTACT_RECIPIENT=francis.cornelia@email.com
```

### Gmail App Password Steps:
1. Enable 2-Step Verification on your Google Account
2. Go to: Google Account → Security → App Passwords
3. Create an App Password for "Mail"
4. Paste the 16-character password into EMAIL_HOST_PASSWORD

## Pages
| URL          | Page         |
|--------------|--------------|
| /            | Home         |
| /about/      | About        |
| /projects/   | Projects     |
| /skills/     | Skills       |
| /education/  | Education    |
| /contact/    | Contact Form |
