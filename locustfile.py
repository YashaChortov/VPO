import os
import random

import django
from locust import HttpUser, between, task

# Настройка Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "autosalon_project.settings")
django.setup()

# Предварительно созданные ID товаров и новостей
PRODUCT_IDS = list(range(1, 10))
NEWS_IDS = list(range(1, 3))

class AutoSalonUser(HttpUser):
    wait_time = between(2, 5)  # пауза между действиями 2-5 секунд

    @task(8)  # 40%
    def view_catalog(self):
        self.client.get("/main/")

    @task(6)  # 30%
    def view_product(self):
        product_id = random.choice(PRODUCT_IDS)
        self.client.get(f"/main/product/{product_id}/")

    @task(3)  # 15%
    def view_my_orders(self):
        self.client.get("/main/my-orders/")

    @task(2)  # 10%
    def view_news(self):
        self.client.get("/news/")

    @task(1)  # 5%
    def view_add_review(self):
        self.client.get("/reviews/add/")
