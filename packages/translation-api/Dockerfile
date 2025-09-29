FROM 3.11.13-bookworm
COPY . .
RUN python3 -m venv venv && . ./venv/bin/activate && pip install -r requirements.txt 
ENTRYPOINT python main.py