# ShadowRaid Rust

ShadowRaid Rust es una web orientada a la comunidad de Rust con dos secciones principales:

- Raid Calculator: calcula coste de raideo por estructura, metodo y cantidad.
- Recomendador de Builds: permite publicar builds con descripcion y enlace de video (UI local por ahora).

Todo el proyecto funciona en contenedores con Docker Compose.

## Stack

- Frontend: Vue 3 + Vite + Tailwind CSS
- Backend: FastAPI (Python)
- Base de datos: MongoDB
- Admin DB: Mongo Express
- Infra: Docker Compose + Nginx

## Funcionalidades actuales

### 1) Raid Calculator

- Seleccion de estructura (doors/walls/external)
- Seleccion de metodo de raideo (o modo auto recomendado)
- Calculo por cantidad
- Tabla de raid plan con acumulados
- Totales globales de explosivos y sulfur
- UI oscura gris con acentos neon morados

### 2) Recomendador de Builds

- Menu en header para cambiar de seccion
- Formulario para subir build:
	- nombre
	- autor
	- enlace de video
	- notas
- Listado de builds publicados en la misma vista (estado local en frontend)

## URLs locales

- Frontend: http://localhost:8080
- Backend API root: http://localhost:8080/api
- Health check: http://localhost:8080/api/health
- Mongo Express: http://localhost:8081

## Credenciales de desarrollo

### Mongo Express

- Usuario web: `admin`
- Password web: `admin123`

### MongoDB (root)

- Usuario: `root`
- Password: `rootpass`

## Ejecutar en local

### Requisitos

- Docker Desktop
- Docker Compose

### Levantar todo

```bash
docker compose up --build -d
```

### Ver logs (opcional)

```bash
docker compose logs -f
```

### Parar servicios

```bash
docker compose down
```

## Estructura del proyecto

```text
.
├── backend/
│   ├── app/
│   │   └── main.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── style.css
│   ├── Dockerfile
│   ├── nginx.conf
│   └── package.json
├── docker-compose.yml
└── README.md
```

## Notas

- Actualmente el Recomendador de Builds guarda datos en memoria del frontend (no persistente).
- MongoDB ya esta disponible para persistir builds en una siguiente iteracion.

## Roadmap sugerido

- Persistir builds en FastAPI + MongoDB
- Sistema de votos/likes para builds
- Filtros por tipo de base (solo, duo, trio, clan)
- Subida de imagen de preview por build

## Licencia

Puedes usar este proyecto como base para tu servidor/comunidad Rust.
