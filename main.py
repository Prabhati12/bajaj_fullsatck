
from fastapi import FastAPI
from pydantic import BaseModel, ValidationError
from typing import List
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(
    title="BFHL FastAPI Service",
    description="POST /bfhl to process the array per the problem statement.",
    version="1.0.0",
)

# Allow all origins for simplicity (you can restrict this later)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Configuration via environment variables ---
# Defaults are provided; override on Render with Environment Variables
FULL_NAME = os.getenv("FULL_NAME", "prabhati bhatt")  # lowercase will be enforced
DOB_DDMMYYYY = os.getenv("DOB_DDMMYYYY", "12122003")
EMAIL = os.getenv("EMAIL", "prabhati@example.com")
ROLL_NUMBER = os.getenv("ROLL_NUMBER", "ABC123")

def make_user_id(full_name: str, dob: str) -> str:
    # full name must be lowercase with underscores
    clean_name = "_".join(full_name.strip().lower().split())
    return f"{clean_name}_{dob}"

class InputData(BaseModel):
    data: List[str]

@app.post("/bfhl")
async def process_bfhl(payload: InputData):
    try:
        items = payload.data

        even_numbers: List[str] = []
        odd_numbers: List[str] = []
        alphabets: List[str] = []
        special_characters: List[str] = []
        sum_numbers = 0

        # Build alphabets list (tokens that are purely alphabetic, uppercased)
        for s in items:
            if s.isdigit():
                n = int(s)
                if n % 2 == 0:
                    even_numbers.append(s)
                else:
                    odd_numbers.append(s)
                sum_numbers += n
            elif s.isalpha():
                alphabets.append(s.upper())
            else:
                # Anything else goes to special characters
                special_characters.append(s)

        # Build concat_string from ALL alphabetical characters present anywhere in the input,
        # reversed, with alternating caps starting with Upper at index 0.
        letters_all = []
        for s in items:
            for ch in s:
                if ch.isalpha():
                    letters_all.append(ch)

        reversed_letters = list(reversed(letters_all))
        concat_chars = []
        for i, ch in enumerate(reversed_letters):
            concat_chars.append(ch.upper() if i % 2 == 0 else ch.lower())
        concat_string = "".join(concat_chars)

        response = {
            "is_success": True,
            "user_id": make_user_id(FULL_NAME, DOB_DDMMYYYY),
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(sum_numbers),
            "concat_string": concat_string,
        }
        return response
    except Exception as e:
        # Graceful error response
        return {
            "is_success": False,
            "user_id": make_user_id(FULL_NAME, DOB_DDMMYYYY),
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": [],
            "even_numbers": [],
            "alphabets": [],
            "special_characters": [],
            "sum": "0",
            "concat_string": "",
            "error": str(e),
        }
