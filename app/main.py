from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI(title="Melio FastAPI App")

    @app.get("/")
    async def read_root() -> dict[str, str]:
        return {"message": "Hello from FastAPI"}

    return app


app = create_app()

