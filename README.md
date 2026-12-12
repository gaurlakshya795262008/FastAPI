# 🚀 FastAPI: Basic to Production (Forever Reference Guide)

A crisp, practical handbook covering everything from FastAPI fundamentals and production architecture to background tasks and Generative AI / Agent APIs.

---

## 1. Core Concepts: How the Web & APIs Work
* **Frontend vs Backend:** Frontend is the UI (Browser/App); Backend is the server logic, validation, and data layer that communicates via HTTP/JSON.
* **Ports & Hosts:**
  * `0.0.0.0:8000` in terminal means the server is listening on all network interfaces.
  * Open **`http://127.0.0.1:8000`** or **`http://localhost:8000`** in your browser (`0.0.0.0` does not open directly in browsers).
  * Interactive Swagger Docs: **`http://127.0.0.1:8000/docs`**
* **HTTP Methods & CRUD:**
  * `GET` $\rightarrow$ Read data
  * `POST` $\rightarrow$ Create new data
  * `PUT` / `PATCH` $\rightarrow$ Update existing data (full vs partial)
  * `DELETE` $\rightarrow$ Remove data

---

## 2. Setup & Running FastAPI
```bash
# 1. Create & activate virtual environment (Windows PowerShell)
python -m venv env
.\env\Scripts\Activate.ps1

# 2. Install FastAPI with standard CLI & dependencies
pip install "fastapi[standard]"

# 3. Run in development mode (auto-reloads on save)
fastapi dev main.py

# 4. Run in production mode
fastapi run main.py
```

---

## 3. Production Folder Structure
Keep code modular so it scales cleanly:
```text
FastAPI_Prod/
├── main.py              # App entry point, middleware, router registration
├── models.py            # Pydantic schemas (DTOs for Request & Response)
├── dependencies.py      # Shared dependencies (Auth, DB session, Rate limits)
├── routers/             # Feature-based route files
│   ├── products.py
│   └── notifications.py
├── services/            # Core business logic & LLM/Agent workflows
├── utils/               # Pure reusable helpers (file I/O, formatting, tokens)
├── data/                # Local JSON/static data (for prototyping)
├── .env                 # Secrets & API keys (NEVER commit to Git)
└── requirements.txt     # Pinned dependencies
```

---

## 4. Routing, Parameters & Decorator Options
### Path vs Query Parameters
* **Path Parameter:** Identifies a specific resource $\rightarrow$ `/products/{product_id}`
* **Query Parameter:** Filters, sorts, or paginates $\rightarrow$ `/products?category=clothing&limit=10`
* **Rule:** Always define static routes (e.g., `/products/featured`) **before** dynamic routes (`/products/{product_id}`).

### Modular Routes (`APIRouter`) & Key Options
```python
from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/products", tags=["Products"])

@router.get(
    "/{product_id}",
    status_code=status.HTTP_200_OK,
    summary="Get a single product",
    description="Fetch product details by ID or raise 404 if not found."
)
def get_product(product_id: int):
    # Lookup logic here
    raise HTTPException(status_code=404, detail="Product not found")
```
* **Common Route Options:** `response_model`, `status_code`, `tags`, `summary`, `description`, `dependencies`, `deprecated=True`.
* **Register in `main.py`:** `app.include_router(products.router)`

---

## 5. HTTP Status Codes & Error Handling
Always return accurate status codes so clients know what happened:
* `200 OK` $\rightarrow$ Standard success (`GET`, `PUT`)
* `201 Created` $\rightarrow$ Resource successfully created (`POST`)
* `204 No Content` $\rightarrow$ Deleted successfully, empty body (`DELETE`)
* `400 Bad Request` $\rightarrow$ Invalid client logic/input
* `401 Unauthorized` / `403 Forbidden` $\rightarrow$ Missing login vs no permission
* `404 Not Found` $\rightarrow$ Resource doesn't exist
* `422 Unprocessable Entity` $\rightarrow$ Automatic Pydantic validation failure
* `500 Internal Server Error` $\rightarrow$ Unhandled server crash

```python
from fastapi import HTTPException, status

if not item:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Item does not exist"
    )
```

---

## 6. Pydantic DTOs (Data Transfer Objects)
Use separate models for **Create**, **Update**, and **Response** so internal fields aren't exposed or required unnecessarily:
```python
from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    price: float = Field(..., gt=0)
    category: str
    stock: int = Field(default=0, ge=0)

class ProductResponse(ProductCreate):
    id: int
```

---

## 7. Background Tasks & Sending Emails
Use `BackgroundTasks` when an action (like sending an email or logging analytics) shouldn't block the user's API response:
```python
from fastapi import BackgroundTasks, FastAPI

app = FastAPI()

def send_welcome_email(email: str):
    # Integrate FastAPI-Mail / SMTP logic here
    print(f"Sending email to {email}...")

@app.post("/register", status_code=201)
def register_user(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_welcome_email, email)
    return {"message": "User registered. Confirmation email queued."}
```

---

## 8. Generative AI, LangChain & AI Agents as APIs
* **LLMs & LangChain / Groq:** Keep API keys (`GROQ_API_KEY`, `OPENAI_API_KEY`) in `.env` and load them via `pydantic-settings` or `python-dotenv`. Put chain/graph logic inside `services/`.
* **AI Agents with Tools:** An agent combines an **LLM (reasoning)** + **Tools (actions/APIs/DB)** + **Memory/State** to decide what steps to take dynamically.
* **Deploying Agents as REST APIs:**
  * Expose chains/agents via **LangServe** (`add_routes(app, chain, path="/agent")`) or custom FastAPI endpoints (`/chat`, `/invoke`, `/stream`).
  * Connect any frontend / Agent Chat UI to your FastAPI endpoint using standard HTTP/SSE streaming.

---

## 9. How Real Engineers Work (Workflow & Rules)
1. **Don't Memorize Syntax:** Memorize *concepts* (HTTP lifecycle, validation, async vs sync, state flow). Look up exact parameters on the spot.
2. **VS Code Superpowers:**
   * **`F12` (or `Ctrl + Click`):** Jump directly into library source code (`FastAPI`, `APIRouter`, `LangChain`) inside `env/`.
   * **`Alt + F12`:** Peek definition without leaving your current file.
   * **Hover Tooltip:** Read docstrings and type hints immediately.
3. **Production Checklist:**
   * Keep secrets in `.env` (never hardcoded).
   * Validate all inputs & outputs with Pydantic.
   * Use `utils/` only for pure, generic helpers—keep business logic in `services/`.
   * Handle errors gracefully with proper `HTTPException` codes and structured logging.