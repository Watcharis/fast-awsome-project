from fastapi import FastAPI, Request, Response, Depends
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
import time

async def display_time_header(request: Request, call_next: RequestResponseEndpoint) -> Response:
    print("Middleware: Measuring process time")
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    print(f"Process time: {process_time:.4f} seconds")
    return response