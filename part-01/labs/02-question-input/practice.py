from api import api_request
question = "   "
payload = {"question": question, "category": "요금"}
api_request("POST", "/api/echo", payload)
