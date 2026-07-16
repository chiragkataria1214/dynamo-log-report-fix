FROM public.ecr.aws/docker/library/python:3.13-slim-bookworm@sha256:01f42367a0a94ad4bc17111776fd66e3500c1d87c15bbd6055b7371d39c124fb

# Test dependencies baked into the single image; the verifier installs nothing.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Pre-create the agent output dir and the verifier log dir (the verifier's
# stdout/reward redirect targets /logs/verifier, which must exist beforehand).
RUN mkdir -p /app /logs/verifier

# Only the input log is copied into the agent image. No solution/ or tests/.
COPY access.log /app/access.log
