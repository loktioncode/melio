from fastapi import FastAPI

from .auth import AuthService
from .config import get_settings, settings_to_dict
from .routes import api_router
from .schemas import HealthResponse, Message
from .storage import BookRepository, UserRepository, seed_data


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name)

    user_repo = UserRepository()
    book_repo = BookRepository()
    auth_service = AuthService(settings)

    seed_data(user_repo, book_repo, auth_service.hash_password)

    app.state.user_repo = user_repo
    app.state.book_repo = book_repo
    app.state.auth_service = auth_service
    app.state.settings = settings

    @app.get("/", response_model=Message)
    async def read_root() -> Message:
        return Message(message="Bookstore PoC API is running")

    @app.get("/health", response_model=HealthResponse)
    async def healthcheck() -> HealthResponse:
        info = settings_to_dict(settings)
        return HealthResponse(status="ok", **info)

    app.include_router(api_router)
    return app


app = create_app()