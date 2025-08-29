
# BFHL FastAPI — `/bfhl` (POST)

A minimal REST API that accepts a JSON array and returns:
- `is_success` (boolean)
- `user_id` — `{full_name_ddmmyyyy}` (full name in lowercase, spaces -> underscores)
- `email`
- `roll_number`
- `odd_numbers` (strings)
- `even_numbers` (strings)
- `alphabets` (uppercased strings that were purely alphabetic tokens)
- `special_characters`
- `sum` (string)
- `concat_string` — all alphabetic **characters** found in the input (from all tokens), reversed, with **alternating caps** starting uppercase

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to try the POST `/bfhl` route.

## Configure identity

By default the service uses these environment variables (set them on Render):

- `FULL_NAME` (e.g. `Prabhati Bhatt`)
- `DOB_DDMMYYYY` (e.g. `12122003`)
- `EMAIL` (e.g. `prabhati@example.com`)
- `ROLL_NUMBER` (e.g. `ABC123`)

`user_id` is computed as `{full_name_lower_underscored}_{DOB_DDMMYYYY}`.

## Deploy to Render (Blueprint)

1. Fork or upload this repo to your **public GitHub** account.
2. Go to https://render.com → **New** → **Blueprint**.
3. Connect your repo and ensure `render.yaml` is detected.
4. Set environment variables:
   - `FULL_NAME`
   - `DOB_DDMMYYYY`
   - `EMAIL`
   - `ROLL_NUMBER`
5. Click **Deploy**.
6. After deployment, your endpoint will be:

```
POST https://<your-service>.onrender.com/bfhl
```

## Deploy to Render (Web Service)

Alternatively:

1. New → **Web Service** → pick this repo.
2. Environment: **Python**.
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Set the four environment variables.
6. Deploy.

## Example

**Request**
```json
{ "data": ["a","1","334","4","R","$"] }
```

**Response**
```json
{
  "is_success": true,
  "user_id": "prabhati_bhatt_12122003",
  "email": "prabhati@example.com",
  "roll_number": "ABC123",
  "odd_numbers": ["1"],
  "even_numbers": ["334","4"],
  "alphabets": ["A","R"],
  "special_characters": ["$"],
  "sum": "339",
  "concat_string": "Ra"
}
```

## Notes

- Numbers are kept and returned as **strings**.
- If the request body is malformed, FastAPI will return a 422 validation error; for otherwise handled exceptions inside the route you'll get `"is_success": false` with your `user_id` still present.
