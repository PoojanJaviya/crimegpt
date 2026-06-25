# CrimeGPT

An AI‑driven legal document automation platform for Indian police officers.

## Quick start

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

```bash
# Frontend
cd frontend
npm install
npm run dev
```

> Remember to create the `.env` files and replace placeholder values.

## Project structure

```
CrimeGPT/
├── backend/
│   ├── main.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── cases.py
│   │   ├── documents.py
│   │   ├── ai.py
│   │   └── auth.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── case.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── claude_service.py
│   │   ├── nlp_service.py
│   │   ├── doc_service.py
│   │   └── translate_service.py
│   ├── database.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── .env.example
│   ├── src/
│   │   ├── index.jsx
│   │   ├── App.jsx
│   │   ├── api/client.js
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── NewCase.jsx
│   │   │   ├── CaseDetail.jsx
│   │   │   └── DocumentViewer.jsx
│   │   └── index.css
└── README.md
```

---

## Contributions

Feel free to fork, pull requests are welcome!

## License

[MIT](LICENSE)
