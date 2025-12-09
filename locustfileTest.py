from locust import HttpUser, task, between

class APIUser(HttpUser):
    # Simulate a wait time between 1 and 3 seconds between tasks
    wait_time = between(1, 3)

    @task
    def create_user(self):
        # The endpoint relative to the base host
        endpoint = "/api/users"
        
        # The Payload/Body
        payload = {
            "name": "morpheus",
            "job": "leader"
        }
        
        # The Headers
        headers = {
            "x-api-key": "YOUR_API_KEY",
            "Content-Type": "application/json"
        }

        # Sending the POST request
        # 'json=payload' automatically handles serialization and content-type
        self.client.post(endpoint, json=payload, headers=headers)