# Joins everything. Run: uvicorn main:app --reload
import contextlib, uuid, secrets
from fastapi import FastAPI, Request, Body
from fastapi.responses import JSONResponse
import auth
from mcp_server import mcp

mcp_app = mcp.streamable_http_app()   # serves /mcp

@contextlib.asynccontextmanager
async def lifespan(app):
    async with mcp.session_manager.run():
        yield
app = FastAPI(lifespan=lifespan)
@app.get("/")
async def home():
    return {
        "message": "Welcome to Twiggy Genie! 🍜",
        "status": "running",
        "docs": "/docs",
        "mcp": "/mcp"
    }

@app.middleware("http")
async def protect_mcp(request: Request, call_next):
    if request.url.path.startswith("/mcp"):
        token = request.headers.get("authorization", "").removeprefix("Bearer ")
        if not auth.user_from_token(token):
            return JSONResponse({"error": "invalid token"}, status_code=401)
    return await call_next(request)

@app.exception_handler(ValueError)
async def bad_input(request, error):
    return JSONResponse({"error": str(error)}, status_code=400)

@app.post("/api/signup")
def signup(body: dict = Body()):
    return {"token": auth.sign_up(body.get("email", ""), body.get("password", ""), body.get("profile", {}))}

@app.post("/api/login")
def login(body: dict = Body()):
    return {"token": auth.log_in(body.get("email", ""), body.get("password", ""))}

@app.post("/api/eval/token")   # required by the organizers' tests
def eval_token(profile: dict = Body()):
    return {"token": auth.sign_up(f"eval-{uuid.uuid4()}@test.local", secrets.token_urlsafe(16), profile)}

app.mount("/mcp/", mcp_app)  # keep this last
