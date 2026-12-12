# Missing Person Detection System

A Python and Streamlit application for reporting missing person cases and identifying registered faces using camera or uploaded photo scans.

The project contains two portals:

- Public Portal: citizens can create an account, submit missing person reports, upload a clear face photo, and track their submitted cases.
- Official Portal: officials can view cases, register cases, scan faces through camera, search using uploaded images, mark cases as found, and send alert emails when a match is detected.

## Main Features

- Public user registration and login
- Missing person report submission
- Official dashboard for case management
- Face encoding from uploaded images
- Face matching using camera frames
- Search by uploaded photo or camera snapshot
- SQLite database storage
- Case status update: pending or found
- Email alert support for detected matches

## Technology Used

- Python
- Streamlit
- OpenCV
- face-recognition
- NumPy
- Pandas
- SQLite

## Project Structure

```txt
project-folder/
|-- apps/
|   |-- admin_app.py
|   `-- public_app.py
|-- core/
|   |-- alert_system.py
|   |-- database.py
|   |-- face_engine.py
|   `-- streamlit_theme.py
|-- known_faces/
|-- uploads/
|-- requirements.txt
|-- README.md
```

The database file `missing_person_system.db` is created automatically when the app runs.

## Requirements

Recommended Python version:

```txt
Python 3.10 or Python 3.11
```

Install the required libraries from `requirements.txt`:

```txt
streamlit==1.44.1
opencv-python==4.11.0.86
face-recognition==1.3.0
numpy==1.26.4
pandas==2.2.3
```

## Installation

Open a terminal or command prompt inside the project root folder.

Install dependencies:

```bash
pip install -r requirements.txt
```

If `pip` is not recognized, use:

```bash
python -m pip install -r requirements.txt
```

If `face-recognition` fails to install on Windows, the issue is usually related to `dlib`. Use Python 3.10 or 3.11 and install a compatible `dlib` wheel before installing the requirements again.

## How To Run

Run all commands from the project root folder.

Start the Public Portal:

```bash
streamlit run apps/public_app.py
```

Start the Official Portal:

```bash
streamlit run apps/admin_app.py
```

If `streamlit` is not recognized:

```bash
python -m streamlit run apps/public_app.py
```

```bash
python -m streamlit run apps/admin_app.py
```

After running a command, Streamlit will show a local URL in the terminal. Open that URL in a browser.

## Official Login

Default official login:

```txt
Username: admin
Password: admin123
```

Alternative official login:

```txt
Username: sabari
Password: santa123
```

For real-world use, change these credentials or move them to a secure database or environment variables.

## Basic Workflow

1. Start the Public Portal.
2. Create a public user account.
3. Submit a missing person report with a clear front-face photo.
4. Start the Official Portal.
5. Login as an official user.
6. Open `View Cases` to check submitted reports.
7. Use `Scan Camera` or `Find Person` to identify a matching face.
8. Mark the case as found when the person is identified.

## Photo Guidelines

For better face detection:

- Upload only one person's face in the photo.
- Use a clear front-facing image.
- Avoid group photos.
- Avoid dark, blurry, or low-resolution images.
- Avoid sunglasses, masks, or heavy face coverings.
- Keep the face close enough to the camera during scanning.
- Use good lighting.

## Database

The app uses SQLite and automatically creates:

```txt
missing_person_system.db
```

This database stores:

- User accounts
- Missing person case details
- Photo paths
- Face encodings
- Case status

To reset all data:

1. Stop both Streamlit apps.
2. Delete `missing_person_system.db`.
3. Start the apps again.

The database will be recreated automatically.

## Email Alerts

Email alert code is located in:

```txt
core/alert_system.py
```

For security, do not share real email passwords or app passwords publicly. Use environment variables for production use.

## Troubleshooting

### `streamlit` is not recognized

Run:

```bash
python -m streamlit run apps/public_app.py
```

or reinstall requirements:

```bash
python -m pip install -r requirements.txt
```

### Face not detected

Use a clearer photo with one front-facing face. Improve lighting and avoid blurry images.

### No match found

Make sure the case was registered successfully with a detectable face. If the old case was saved without face encoding, delete it and register again with a better photo.

### Camera not opening

Check that:

- The camera is connected.
- Browser camera permission is allowed.
- No other application is using the camera.
- The correct camera device is available.

### `face-recognition` or `dlib` installation error

Use Python 3.10 or 3.11. On Windows, install a compatible `dlib` wheel first, then run:

```bash
pip install -r requirements.txt
```
## Important Notes

- Run commands from the project root folder.
- Batch files are optional and may not work after moving the folder to another computer.
- The recommended run method is `streamlit run apps/public_app.py` and `streamlit run apps/admin_app.py`.
- Restart the app after changing code or resetting the database.
