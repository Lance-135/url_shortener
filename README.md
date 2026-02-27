# URL Shortener

A full-stack URL shortener with click analytics and rate limiting.

## Tech Stack

- **Frontend(frontend)** — React + Vite
- **Backend(shortner)** — FastAPI
- **Database** — PostgreSQL

## Running the Project

Make sure you have Docker and Docker Compose installed, then from the root folder:

```bash
docker compose up --build
```
| Service  | URL                   |
|----------|-----------------------|
| Frontend | http://localhost:5173 |
| Backend  | http://localhost:8000 |

## Rate Limiting

Rate limiting is implemented as a custom FastAPI dependency in `app/dependency.py` using the **fixed window algorithm**, backed by a `frequency` table in PostgreSQL.

### How it works

When a user attempts to create a short URL, the dependency checks their IP address against the frequency table:

1. **First request** — A new record is created storing the IP and the current timestamp (`window_start_at`).
2. **Subsequent requests** — The dependency checks whether `window_start_at` is within the last 60 seconds.
   - **Within the window** — If the request count is below the limit (5), the counter is incremented and the request is allowed. If the counter has hit the limit, the request is rejected with a `429 Too Many Requests` response containing a `wait_time` value, calculated as:
     ```
     wait_time = 60 - (current_time - window_start_at)
     ```
   - **Outside the window** — The record is updated: `window_start_at` is reset to now and the counter is set back to 1. The request is allowed.

The frontend uses the returned `wait_time` to display a countdown timer to the user.

Note: To avoid any confusions, I omitted .env files for the backend and instead pasted their contents in the attributes of Settings class in app/settings.py file. Therefore, the attributes of Settings class now contain actual values instead of a template.

