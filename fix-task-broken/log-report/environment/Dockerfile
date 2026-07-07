FROM python:3.13.0-slim@sha256:b0c5cb8792bf58879f532c1e10f44e1af02d72735758374198f9717d67a7ae52

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
COPY solution_hint.py /app/solution_hint.py
