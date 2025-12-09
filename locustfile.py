import random
import string
from locust import FastHttpUser, task, constant

class ShortenerUser(FastHttpUser):
    # Each user waits 1 second between requests.
    # Therefore: 1000 Users = 1000 Requests Per Second.
    wait_time = constant(0)

    @task
    def shorten_url(self):
        # Generate a random URL to prevent caching or duplicate errors
        random_string = ''.join(random.choices(string.ascii_lowercase, k=10))
        target_url = f"https://example.com/{random_string}"

        # The JSON payload matching your API
        payload = {
            "originalUrl": target_url
        }

        # Send POST request to http://localhost:8080/api/shorten
        with self.client.post("/api/shorten", json=payload, catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Failed with status {response.status_code}: {response.text}")