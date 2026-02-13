import os
import sys

from anthropic import Anthropic
from pydantic import BaseModel

# Step 1: Define EXACTLY what format you want
class MovieInfo(BaseModel):
    title: str      # Must be text
    year: int       # Must be a number
    award: str      # Must be text
    director: str   # Must be text

class MovieList(BaseModel):
    movies: list[MovieInfo]


api_key = os.getenv("ANTHROPIC_API_KEY")
mymodel = os.getenv("MODEL_NAME")

print("--- Environment Debug ---")
print(f"Python Version: {sys.version}")
print(f"ANTHROPIC_API_KEY found: {'YES (starts with ' + api_key[:10] + ')' if api_key else 'NO'}")
print(f"MODEL_NAME found: {mymodel}")
print("-------------------------\n")

# Step 2: Create Claude client
client = Anthropic()


# Step 3: Ask Claude for structured data
response = client.messages.parse(
    model=mymodel,
    max_tokens=4096,
    messages=[{
        "role": "user",
        "content": "Extract key information from these movies : All Academy award winners between 1995 and 2020"
    }],
    output_format=MovieList,
)

# Step 4: Get perfectly formatted data
result = response.parsed_output
for movie in result.movies:
    print(f"Title: {movie.title}")
    print(f"Year: {movie.year}")      # Always a number!
    print(f"Award: {movie.award}")
    print(f"Director: {movie.director}")
    print("-" * 20)