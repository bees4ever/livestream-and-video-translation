#FROM python:3.12-slim-bullseye
FROM python:3.12-alpine

WORKDIR /app
COPY ./app /app
#COPY ./argos_models/argos /app/models/argos
#COPY ./argos_models/opus /app/models/opus
#COPY ./argos_models/self-trained /app/models/self-trained
RUN FORCE_CPU="1"; CUDA_VISIBLE_DEVICES=""; \
       pip install --no-cache-dir -r requirements.txt; \
       pip uninstall -y torch==2.8.0; \
       pip uninstall -y torch torchvision torchaudio bitsandbytes accelerate transformers nvidia-ml-py3 xformers; \
       pip uninstall -y $(pip list | awk '/nvidia/ {print $1}'); \
       pip install --index-url https://download.pytorch.org/whl/cpu torch

EXPOSE 5000
ENTRYPOINT uvicorn main:app --host 0.0.0.0 --port 5000