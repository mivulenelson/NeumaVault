import os
from celery import Celery

# setup celery with rabbitMQ as broker and Redis as backend
celery_app = Celery('vault_tasks',
                    broker='pyamqp://guest@rabbitmq//',
                    backend='redis://redis:6379/0'
                    )

STORAGE_PATH = "/app/vault_server_storage"

@celery_app.task(name="tasks.save_encrypted_file")
def save_encrypted_file(filename, content_bytes):
    if not os.path.exists(STORAGE_PATH):
        os.makedirs(STORAGE_PATH)

    file_location = os.path.join(STORAGE_PATH, filename)
    with open(file_location, "wb") as f:
        f.write(content_bytes)
    return f"File {filename} processed and stored by worker."
