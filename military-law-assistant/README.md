# Military Law Assistant

This project can be shared publicly in two ways:

## Option 1: Quick temporary test link

Use a tunnel if you want people to test your local machine without deploying.

### Cloudflare Tunnel
1. Start the Flask app:
   - `python run.py`
2. In a new terminal, run:
   - `cloudflared tunnel --url http://localhost:5000`
3. Share the generated `https://...trycloudflare.com` link.

### ngrok
1. Start the Flask app:
   - `python run.py`
2. In a new terminal, run:
   - `ngrok http 5000`
3. Share the generated `https://...ngrok-free.app` link.

This is best for short-term testing.

## Option 2: Stable public link with Render

This repository now includes `render.yaml` for deployment.

### Services
- **Frontend**: Flask app
- **Backend API**: Express + MongoDB

### Deploy steps
1. Push the repository to GitHub.
2. In Render, create a new **Blueprint** deployment from the repo.
3. Render will detect `render.yaml` and create:
   - `military-law-assistant-web`
   - `military-law-assistant-api`
4. Set these environment variables before the first successful public test:

#### Flask service
- `OPENAI_API_KEY`
- `FLASK_SECRET_KEY` (Render can generate this)
- `EXPRESS_API_BASE_URL=https://<your-api-service>.onrender.com/api`
- `FLASK_DEBUG=false`

#### Express service
- `MONGODB_URI`
- `CORS_ORIGIN=https://<your-flask-service>.onrender.com`

5. Redeploy if you update the environment variables after the first deploy.
6. Share the **Flask service URL** with testers.

## Health checks

- Flask: `/health`
- Express: `/api/health`

## Notes

- The shareable public link should be the Flask app URL.
- The Express API URL is used in the background for analytics/persistence.
- If you do not want to deploy Express yet, you can leave `EXPRESS_API_BASE_URL` empty and the main assistant UI will still work, but analytics persistence will be skipped.
