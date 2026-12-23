# The approval lock service: Python, gRPC, and the two OpenShell protocol files. No model, no key, no outbound access needed.
FROM python:3.12-slim-bookworm
RUN pip install --no-cache-dir grpcio grpcio-tools
WORKDIR /app
COPY proto ./proto
COPY approval_lock.py ./
RUN mkdir gen && python -m grpc_tools.protoc -Iproto --python_out=gen --grpc_python_out=gen proto/extension.proto proto/supervisor_middleware.proto
USER 1000:1000
CMD ["python", "-u", "approval_lock.py", "/state", "127.0.0.1:50051"]
