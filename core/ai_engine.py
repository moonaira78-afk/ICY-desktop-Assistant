import requests


class AIEngine:

    def __init__(self):
        self.backend_url = "http://127.0.0.1:8000/chat"

    def ask_ai(self, message):

        try:
            response = requests.post(
                self.backend_url,
                json={"message": message},
                timeout=60
            )

            response.raise_for_status()

            data = response.json()

            return data.get("answer", "ICY couldn't generate a response.")

        except requests.exceptions.ConnectionError:
            return "ICY cannot connect to its backend. Please make sure the backend server is running."

        except requests.exceptions.Timeout:
            return "ICY is taking too long to respond. Please try again."

        except requests.exceptions.RequestException as error:
            return f"Backend Error: {error}"

        except Exception as error:
            return f"ICY Error: {error}"