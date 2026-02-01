from fastapi import FastAPI, Depends


class Settings:
    def __init__(self):
        self.api_key: str = "my_secret_api_key"
        self.debug_mode: bool = True


def get_settings() -> Settings:
    return Settings()


app = FastAPI()


@app.get("/config")
def get_config(settings: Settings = Depends(get_settings)):
    return {"api_key": settings.api_key}
