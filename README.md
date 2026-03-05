# Choice Hotels Demo API

A demo API with example endpoints for the **hospitality (HTM)** industry. Built for teaching and demos; not production code.

## Setup

1. **Create and activate a virtual environment:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the service:**

   ```bash
   python app.py
   ```

   API is available at `http://localhost:8000`. Interactive docs: `http://localhost:8000/docs`.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/properties` | List demo hotel properties |
| GET | `/properties/{property_id}` | Get a single property |
| GET | `/properties/{property_id}/rooms` | Room types at a property |
| GET | `/properties/{property_id}/rates` | Sample rates for a property |
| GET | `/amenities` | List amenity reference data |
| GET | `/health` | Health check |

## Example requests

```bash
curl http://localhost:8000/properties
curl http://localhost:8000/properties/prop-001
curl http://localhost:8000/properties/prop-001/rooms
curl http://localhost:8000/properties/prop-001/rates
curl http://localhost:8000/amenities
```

## OpenAPI & Postman

- **OpenAPI spec:** `openapi.yaml` (OpenAPI 3.0). Live JSON: `http://localhost:8000/openapi.json`
- **Swagger UI:** `http://localhost:8000/docs`
- **Postman:** Import `postman_collection.json`; uses `baseUrl` variable (default `http://localhost:8000`).
