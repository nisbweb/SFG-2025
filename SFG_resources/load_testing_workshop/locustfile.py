# locustfile.py
from locust import HttpUser, task, between

class MyUser(HttpUser):
    wait_time = between(1, 3)

    @task(2)
    def load_home(self):
        self.client.get("/")

    @task(1)
    def load_item(self):
        self.client.get("/items/1")
