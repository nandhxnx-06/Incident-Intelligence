
from database import create_table, get_all_incidents

create_table()

print("Database created successfully!")

incidents = get_all_incidents()

print("Existing incidents:", len(incidents))
