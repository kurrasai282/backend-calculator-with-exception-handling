
# ==========================================
# STAGE 1: BUILDER
# ==========================================
FROM python:3.14-slim AS builder

ARG APP=app1

WORKDIR /build

# Create an isolated Python environment
RUN python -m venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

# Copy the selected application's requirements
COPY apps/${APP}/requirements.txt /build/requirements.txt

# Install application dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy and install the common package
COPY shared/ /build/shared/

RUN pip install --no-cache-dir /build/shared "uvicorn[standard]"


# ==========================================
# STAGE 2: PRODUCTION
# ==========================================
FROM python:3.14-slim AS production

ARG APP=app1

WORKDIR /app

# Copy only the virtual environment from builder
COPY --from=builder /opt/venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONPATH="/app"
ENV APP=${APP}
ENV PYTHONUNBUFFERED=1

# Copy application source code
COPY apps/ /app/apps/

# Run the selected FastAPI application
EXPOSE 8000

CMD ["sh", "-c", "uvicorn apps.${APP}.main:app --host 0.0.0.0 --port 8000"]
