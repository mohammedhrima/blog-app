# blog-app

A small **Flask** web app with SQLite-backed user authentication. It serves a few
server-rendered pages (signup, login, home) **and** a JSON API (users, news, JSON login),
documented with **Swagger UI**. Managed with **uv**.

## Features

- Sign up / log in with **hashed passwords** (`werkzeug` pbkdf2:sha256) and parametrized SQL
- Server-rendered pages: `/` (signup), `/login`, `/home`
- JSON API: `GET /users`, `GET /news`, `POST /login` (JSON)
- Interactive API docs (Swagger UI) at **`/api-docs`**

## Tech stack

Python · Flask (application-factory + blueprints) · SQLite · flask-swagger-ui · **uv**

## Project structure

```
blog-app/
├── pyproject.toml          # uv project + dependencies
├── wsgi.py                 # entry point (create_app)
└── app/
    ├── __init__.py         # create_app() factory, registers blueprints + Swagger
    ├── config.py           # config (SECRET_KEY, DATABASE) via env
    ├── db.py               # request-scoped SQLite connection + init
    ├── data.py             # static news data
    ├── openapi.py          # OpenAPI spec (served at /apispec.json)
    ├── routes/
    │   ├── pages.py        # HTML pages + form/JSON auth (blueprint)
    │   └── api.py          # JSON API endpoints (blueprint)
    ├── templates/          # signup / login / home
    └── static/             # CSS
```

## Getting started (uv)

```sh
uv sync                       # create the env from pyproject.toml / uv.lock
uv run python wsgi.py         # http://localhost:5000  (override with PORT=5001)
```

> On macOS, port 5000 is often taken by AirPlay — run with `PORT=5001 uv run python wsgi.py`.

Open **http://localhost:5000/api-docs** for the interactive API docs.

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Signup page |
| GET | `/login` | Login page |
| GET | `/home` | Home page (news feed) |
| POST | `/signup` | Create account (form) |
| POST | `/login` | Log in (form **or** JSON → returns user / 401) |
| GET | `/users` | List users (JSON) |
| GET | `/news` | List news articles (JSON) |
| GET | `/api-docs` | Swagger UI |
