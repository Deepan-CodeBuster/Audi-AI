import pandas as pd
import os

os.makedirs(
    "data",
    exist_ok=True
)

from faker import Faker
import random

fake = Faker()

from datetime import datetime

actions = []

for i in range(1,3001):

    actions.append({

        "id": i,

        "finding_id":
            random.randint(
                1,
                5000
            ),

        "owner":
            fake.name(),

        "due_date":
            fake.date_this_year(),

        "status":
            random.choice([
                "Open",
                "Closed",
                "Overdue"
            ])
    })

pd.DataFrame(
    actions
).to_csv(
    "data/corrective_actions.csv",
    index=False
)