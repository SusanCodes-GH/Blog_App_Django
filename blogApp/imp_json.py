import json
from .models import Wordscramble

with open("questions.json") as f:
    data = json.load(f)

for item in data:
    Wordscramble.objects.create(
        ques = item["ques"],
        clue = item["clue"],
        ans = item["ans"]
    )

print("Inserted successfully")