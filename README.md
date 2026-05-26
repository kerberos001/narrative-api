# Narrative API

API backend para un RPG narrativo impulsado por LLM. Gestiona jugadores, estado del mundo (salud, dinero, suerte), hitos de historia, NPCs y memoria persistente de la trama. Las decisiones del jugador alimentan prompts que se envían a modelos vía [OpenRouter](https://openrouter.ai/), con fallback automático entre varios proveedores.

## Características

- **Narrativa generada por IA**: inicio de partida y continuación de la historia según la opción elegida.
- **Estado del jugador**: HP, energía, dinero, suerte, enfermedad y hitos almacenados en PostgreSQL.
- **Memoria de contexto**: resumen de trama, reglas del mundo y opciones previas para no saturar el contexto del LLM.
- **NPCs y relaciones sociales**: creación dinámica de personajes y vínculos con el jugador.
- **Resiliencia de modelos**: si un modelo excede el timeout o falla, se prueba el siguiente en la cadena.
- **Auditoría**: registro de prompts y respuestas en `ai_logs`.

## Stack tecnológico

| Componente | Tecnología |
|------------|------------|
| Framework HTTP | [FastAPI](https://fastapi.tiangolo.com/) |
| Servidor ASGI | Uvicorn |
| ORM | SQLAlchemy 2.x |
| Base de datos | PostgreSQL 15 |
| Validación | Pydantic v2 |
| LLM | OpenRouter API (`requests`) |
| Contenedores | Docker Compose |

**Python:** 3.9+ (el entorno del repo usa 3.9).

## Arquitectura

```
Cliente
   │
   ▼
FastAPI (app/main.py)
   │
   ▼
Rutas /narrative/*  →  NarrativeService
   │                        │
   │                        ├── Read / Insert / Update repositories
   │                        └── AIRouter → OpenRouterProvider
   ▼
PostgreSQL (rpg_narrative_db)
```

- **`app/api/routes/`**: endpoints HTTP.
- **`app/services/`**: lógica de negocio, prompts y llamadas al LLM.
- **`app/repositories/`**: acceso a datos (CRUD por operación).
- **`app/models/`**: entidades SQLAlchemy.
- **`app/schemas/`**: contratos Pydantic para request/response.
- **`app/core/`**: configuración (`API_KEY`) y plantillas de prompts (`MSG_LLM_001`, `MSG_LLM_002`).

## Modelos LLM (orden de fallback)

`AIRouter` intenta estos modelos en secuencia (timeout por defecto: 100 s):

1. `deepseek/deepseek-chat-v3-0324`
2. `qwen/qwen3-32b`
3. `meta-llama/llama-3.3-70b-instruct`
4. `anthropic/claude-3.7-sonnet`

## Requisitos previos

- Python 3.9+
- Docker y Docker Compose (para PostgreSQL)
- Cuenta y API key en [OpenRouter](https://openrouter.ai/)

## Configuración

### 1. Variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
API_KEY=tu_clave_de_openrouter
```

La aplicación carga esta variable desde `app/core/config.py` con `python-dotenv`.

### 2. Base de datos

Levanta PostgreSQL con el esquema inicial:

```bash
docker compose up -d
```

Esto crea:

| Parámetro | Valor |
|-----------|--------|
| Usuario | `narrative_user` |
| Contraseña | `Password01` |
| Base de datos | `rpg_narrative_db` |
| Puerto | `5432` |

El script `script.sql` se monta en `docker-entrypoint-initdb.d` y crea las tablas al primer arranque del contenedor.

La URL de conexión usada por la app está en `app/db/base.py`:

```
postgresql://narrative_user:Password01@localhost:5432/rpg_narrative_db
```

### 3. Entorno virtual y dependencias

```bash
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución

Desde la raíz del repositorio:

```bash
source venv/bin/activate
uvicorn app.main:app --reload
```

- API: `http://127.0.0.1:8000`
- Documentación interactiva: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

En VS Code/Cursor puedes usar la configuración **Python: FastAPI** en `.vscode/launch.json`.

## Endpoints

Prefijo base: `/narrative`

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/player/{username}` | Obtiene un jugador por `user_name`. `404` si no existe. |
| `POST` | `/create_player/` | Crea jugador, estado físico inicial, hitos y primera narrativa vía LLM. |
| `POST` | `/narrative/` | Devuelve la narrativa y opciones actuales desde memoria LLM. |
| `POST` | `/continue_narrative/` | Continúa la historia según la opción elegida; actualiza estado, NPCs e hitos. |
| `POST` | `/story_milestones/` | Lista los hitos de historia del jugador. |

### Ejemplo: crear jugador

```json
POST /narrative/create_player/
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "user_name": "aventurero",
  "name": "Alex",
  "age": 28,
  "money": 50,
  "final_goal": "Comprar una casa en la ciudad"
}
```

Al crear el jugador, el servicio:

1. Inserta el jugador con HP/energía iniciales (100).
2. Llama al LLM con `MSG_LLM_001` para generar narrativa inicial, reglas del mundo, opciones e hitos.
3. Persiste memoria LLM, narrativa, opciones y logs de IA.

### Ejemplo: continuar narrativa

```json
POST /narrative/continue_narrative/
{
  "player_id": "550e8400-e29b-41d4-a716-446655440000",
  "narrativa": "...",
  "opciones": [
    { "description": "Buscar trabajo en el mercado", "hp": 0, "energy": -10, "money": 0 }
  ]
}
```

La primera opción en `opciones` se usa como acción seleccionada. El backend recalcula HP, energía, dinero y suerte, invoca al LLM con `MSG_LLM_002` y guarda el nuevo estado.

## Esquema de base de datos

| Tabla | Propósito |
|-------|-----------|
| `players` | Datos del jugador, dinero, suerte, día/hora, objetivo final |
| `physical_status` | HP, energía, enfermedad, debuff de suerte |
| `npcs` | Personajes no jugables |
| `social_relationships` | Relación jugador–NPC (afecto, notas) |
| `story_milestones` | Objetivos narrativos y si están completados |
| `llm_memory` | Resumen de trama, reglas del mundo, opciones en JSON |
| `llm_narrative` | Instancias de narrativa por turno |
| `llm_narrative_options` | Opciones con impacto en hp/energy/money |
| `ai_logs` | Historial de prompts y respuestas (JSONB) |

Definición completa en `script.sql`.

## Estructura del proyecto

```
narrative-api/
├── app/
│   ├── api/routes/
│   │   ├── narrative.py      # Endpoints REST
│   │   └── ai_router.py      # Fallback entre modelos LLM
│   ├── core/
│   │   ├── config.py         # API_KEY desde .env
│   │   └── constants.py      # Plantillas de prompts
│   ├── db/base.py            # Engine y sesión SQLAlchemy
│   ├── models/               # Tablas ORM
│   ├── repositories/         # Capa de persistencia
│   ├── schemas/              # DTOs Pydantic
│   ├── services/
│   │   ├── narrative_service.py
│   │   └── open_router_provider.py
│   └── main.py
├── docker-compose.yml
├── script.sql
├── .vscode/launch.json
└── README.md
```

## CORS

La API permite orígenes `*` (desarrollo). Ajusta `allow_origins` en `app/main.py` antes de desplegar en producción.

## Notas de desarrollo

- Los prompts exigen respuesta **solo JSON**; el servicio limpia bloques markdown (` ```json `) antes de parsear.
- La suerte y el estado de enfermedad se calculan en el backend con valores aleatorios antes de cada turno.
- `continue_narrative` espera que el LLM devuelva, entre otros campos, `story_milestone` (lista de hitos completados en ese turno) y opcionalmente `npc` para nuevos personajes.
- No subas `.env` ni claves API al repositorio.

## Licencia

No especificada en el repositorio.
