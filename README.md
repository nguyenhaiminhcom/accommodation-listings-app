# Accommodation Listings App

A study project with a Django REST API and an Expo React Native app for browsing accommodation listings and posts from people looking for accommodation. The repository files indicate work from 2025.

## Features

- Browse rental/accommodation listings and posts from people looking for accommodation, with filters for deposit, number of people, district, and province.
- View listing details, images, address coordinates on a map, and comments.
- Register and log in through the API; user screens include profiles, listing creation, saved listings, and posting history.
- Like and comment on listings, follow users, and view user statistics.
- Display chat conversations and messages backed by Firebase Firestore.
- Expose REST API endpoints and interactive Swagger/ReDoc documentation.

## Tech stack

- Backend: Python, Django 5.1, Django REST Framework, OAuth Toolkit, MySQL, Cloudinary.
- Mobile: JavaScript, React Native, Expo SDK 52, React Navigation, Axios, Firebase Firestore and Auth.

## Project structure

- `AccommodationAPI/` — Django project and `accommodations` app, API routes, models, serializers, migrations, and media.
- `AccommodationMobileApp/` — Expo app, screens/components, Firebase and API configuration, and assets.

## Getting started

### API

Requires Python, MySQL, and the configured external services described below. From the repository root:

```powershell
cd AccommodationAPI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The database name is set in `AccommodationAPI/AccommodationAPI/settings.py`; create that database in MySQL before migrating. The configured database host is blank, so local connectivity is untested and may require a settings change. The app currently targets a private LAN API address in `AccommodationMobileApp/configs/APIs.js`; update it to the API host reachable from your device before connecting the mobile app.

### Mobile app

Requires Node.js and npm. From the repository root:

```powershell
cd AccommodationMobileApp
npm install
npm start
```

The Android, iOS, and web scripts are also available as `npm run android`, `npm run ios`, and `npm run web`. Device and web startup are untested.

## Configuration

`.env.example` lists these environment variable names. Set the values in your local environment; secrets must not be committed. The file is a reference and is not automatically loaded by the commands above.

- API: `DJANGO_SECRET_KEY`, `DB_PASSWORD`, `OAUTH_CLIENT_ID`, `OAUTH_CLIENT_SECRET`, `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`, `GEOCODING_API_KEY`.
- Expo: `EXPO_PUBLIC_OAUTH_CLIENT_ID`, `EXPO_PUBLIC_OAUTH_CLIENT_SECRET`, `EXPO_PUBLIC_FIREBASE_API_KEY`, `EXPO_PUBLIC_FIREBASE_APP_ID`, `EXPO_PUBLIC_FIREBASE_SENDER_ID`, `EXPO_PUBLIC_FIREBASE_MEASUREMENT_ID`.

## Notes

- The API settings currently enable Django debug mode and allow only configured hosts; review these settings before using another environment.
- Email notification code expects local Gmail OAuth credential files (`credentials.json` and `token.json`), which are not included. That flow is untested.
- API docs are mounted at `/swagger/` and `/redoc/` when the API is running.

More projects: https://nguyenhaiminh.com
