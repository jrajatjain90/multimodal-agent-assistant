from inspect_image import inspect_image
from action_agent import draft_ticket

with open("product.jpg", "rb") as f:
    result = inspect_image(f.read())

print(draft_ticket(result))