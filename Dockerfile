FROM python:3.12-slim

# Install available Debian security updates and clean package lists.
RUN apt-get update \
    && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

## Apply pending database migrations before starting Django.
# The database is stored in /app/data/db.sqlite3,
# which is mounted from the Kubernetes persistent volume.
CMD ["sh", "-c", "python manage.py migrate && exec python manage.py runserver 0.0.0.0:8000"]