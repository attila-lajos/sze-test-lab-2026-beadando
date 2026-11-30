import random
from locust import HttpUser, task, between

class TodoUser(HttpUser):
    # Simulate a wait time between 1 and 2.5 seconds after each task
    wait_time = between(1, 2.5)
    
    # This task will be executed 3 times as often as other tasks (due to weight=3)
    @task(3)
    def get_sum(self):
        """
        Simulates a user fetching the sum.
        """
        self.client.get("/sum", name="/sum (GET)")

    @task(1)
    def add(self):
        """
        Simulates a user sending an add request
        """
        new_value = random.randint(1, 1000)
        self.client.post(
            "/sum/add",
            json={"value": new_value},
            name="/sum/add (POST)"
        )
