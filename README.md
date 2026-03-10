# PythonFlaskAndFastAPI

## ✅ Status: Done

## Beskrivelse
En Todo API bygget med Flask og FastAPI med en Nginx frontend.

## Endpoints
| Method | URL | Beskrivelse |
|--------|-----|-------------|
| GET | /api/todos | Hent alle todos |
| POST | /api/todos | Opret ny todo |
| GET | /api/todos/{id} | Hent specifik todo |
| PUT | /api/todos/{id} | Opdater todo |
| DELETE | /api/todos/{id} | Slet todo |

## Kør applikationen

### Flask
```sh
python app.py
```

### FastAPI
```sh
fastapi dev fastapi/main.py
```

### Docker
```sh
docker build -t todo-app .
docker run -p 80:80 todo-app
```