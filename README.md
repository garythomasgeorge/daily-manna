# Manna - Daily Bible Promise Generator

A clean, minimalist web application that delivers encouraging Bible promises at the click of a button. Built with React and FastAPI, deployed on Google Cloud Run.

## 🌟 Features

- **Random Promise Display**: Click to receive a randomly selected Bible promise
- **Admin Portal**: Secure upload interface for adding new promises via PDF, DOCX, or TXT files
- **Automatic Parsing**: Intelligent extraction of verses and citations from uploaded documents
- **Cryptographically Secure Randomness**: True randomness using Python's `secrets` module
- **Pre-seeded Database**: 42+ promises included out of the box
- **Responsive Design**: Clean, minimalist UI with smooth animations

## 🚀 Live Demo

Visit the live application: [https://manna-promise-generator-30126798651.us-central1.run.app](https://manna-promise-generator-30126798651.us-central1.run.app)

## 🏗️ Architecture

- **Frontend**: React (Vite) with React Router
- **Backend**: FastAPI (Python)
- **Database**: SQLite (pre-seeded and baked into Docker image)
- **Deployment**: Google Cloud Run
- **File Parsing**: PyMuPDF (PDF) and python-docx (Word)

## 📋 Prerequisites

- Python 3.11+
- Node.js 20+
- Google Cloud SDK (for deployment)

## 🛠️ Local Development

### Quick Start

Run the application locally without Docker:

```bash
./start_dev.sh
```

This will start:
- Backend API at `http://localhost:8000`
- Frontend at `http://localhost:5173`

### Manual Setup

1. **Backend Setup**:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd backend
uvicorn main:app --reload
```

2. **Frontend Setup**:
```bash
cd frontend
npm install
npm run dev
```

## 📦 Database Management

### Seeding the Database

To populate the database with promises from a PDF/DOCX file:

```bash
# Place your file in backend/ directory
source venv/bin/activate
python -m backend.seed
```

The parser expects the format: `[Promise Text] [Book] [Chapter]:[Verse]`

Example: `For God so loved the world... John 3:16`

### Cleaning Up Data

To remove leading numbers from existing promises:

```bash
source venv/bin/activate
python backend/cleanup.py
```

## 🔐 Admin Access

Access the admin portal at `/admin`. Authentication is verified on the backend (`POST /auth/login`) using environment variables:

- **`ADMIN_USERNAME`**: defaults to `admin`
- **`ADMIN_PASSWORD`**: required (configured via Secret Manager secret `gloria-promises-admin-password` on Cloud Run)

## 🚢 Deployment

### Deploy to Google Cloud Run

```bash
./deploy_cloud_run.sh
```

This script will:
1. Build the Docker image using Cloud Build
2. Push to Google Container Registry
3. Deploy to Cloud Run
4. Output the service URL

### Prerequisites for Deployment

- Authenticated with Google Cloud: `gcloud auth login`
- Project configured: `gcloud config set project [PROJECT_ID]`

## 📁 Project Structure

```
manna_bible_promise_generator/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── database.py          # SQLite connection
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── parser.py            # Document parsing logic
│   ├── seed.py              # Database seeding script
│   ├── cleanup.py           # Data cleanup utility
│   └── sql_app.db           # Pre-seeded database
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── PromiseDisplay.jsx
│   │   │   ├── UploadForm.jsx
│   │   │   └── AdminLogin.jsx
│   │   ├── App.jsx
│   │   └── index.css
│   └── package.json
├── Dockerfile               # Multi-stage build
├── requirements.txt         # Python dependencies
├── deploy_cloud_run.sh      # Deployment script
├── start_dev.sh             # Local development script
└── README.md
```

## 🔧 API Endpoints

- `GET /promise/random` - Fetch a random promise
- `POST /upload` - Upload new promises (multipart/form-data)

## 🎨 Design Philosophy

- **Minimalist**: Clean typography, ample whitespace, calming colors
- **Accessible**: Semantic HTML, proper heading structure
- **Performant**: Optimized builds, efficient database queries
- **Secure**: Cryptographically secure randomness, simple authentication

## 📝 Adding New Promises

1. Navigate to `/admin` and log in
2. Upload a PDF, DOCX, or TXT file
3. Ensure format: `[Text] [Book] [Chapter]:[Verse]`
4. The system automatically parses and adds to database

For production updates:
1. Add new file to `backend/` directory locally
2. Run `python -m backend.seed`
3. Run `./deploy_cloud_run.sh`

## 🤝 Contributing

This is a personal project, but suggestions are welcome via issues.

## 📄 License

MIT License - feel free to use this project as inspiration for your own applications.

## 🙏 Acknowledgments

Built with love to provide daily encouragement through God's promises.
