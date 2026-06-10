from supabase_client import supabase

departments = [
    "Finance",
    "IT",
    "HR",
    "Operations",
    "Compliance",
    "Security"
]

for dept in departments:

    supabase.table(
        "departments"
    ).insert({
        "name": dept
    }).execute()