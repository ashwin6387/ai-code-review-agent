from app.main import run_pipeline

repo = "https://github.com/pallets/flask"

reviews = run_pipeline(repo)

print(reviews)