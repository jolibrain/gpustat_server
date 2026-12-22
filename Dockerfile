FROM docker.jolibrain.com/gpustat_server@sha256:6215380c36753607e97005d4e0b83e9d060c1ed3b6d2db380f5a30d15f736e80
WORKDIR /app
COPY gpustat_server/ gpustat_server/
CMD ["python3", "-m", "gpustat_server", "--host", "0.0.0.0"]
