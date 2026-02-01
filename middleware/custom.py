from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware
import time


app = FastAPI()


class TimerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        start_time = time.time()
        response = await call_next(request)
        duration = time.time() - start_time
        print(f"Request: {request.url.path} processed in {duration:.4f} seconds")
        return response


app.add_middleware(
    TimerMiddleware,
    # This middleware can be used to measure request processing time
)


@app.get("/hello")
async def hello():
    for _ in range(1000000):  # Simulate some processing
        pass
    return {"detail": "Hello, World!"}
