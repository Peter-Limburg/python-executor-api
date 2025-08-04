# --- Pin to python:3.11-slim-bullseye (locked image for reproducability) ---
FROM python@sha256:9e25f400253a5fa3191813d6a67eb801ca1e6f012b3bd2588fa6920b59e3eba6

# --- Env setup ---
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# --- System dependencies for nsjail ---
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    clang \
    libprotobuf-dev \
    libnl-route-3-dev \
    protobuf-compiler \
    pkg-config \
    libcap-dev \
    libseccomp-dev \
    flex \
    bison \
    curl \
    ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# --- Clone and make nsjail fromm source ---
RUN git clone https://github.com/google/nsjail.git /opt/nsjail && \
    cd /opt/nsjail && \
    make && \
    cp nsjail /usr/local/bin/nsjail && \
    strip /usr/local/bin/nsjail

# --- Working directory ---
WORKDIR /app

# --- Python dependencies ---
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
#make python3 visible in nsjail chroot
RUN ln -s /usr/local/bin/python3 /usr/bin/python3
# --- Copy application code ---
COPY . .

# --- Expose Cloud Run port ---
EXPOSE 8080

# --- Run the Flask app ---
CMD ["python", "app.py"]
