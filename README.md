# MEHAR VELLUM — Streamlit V1

## Upload these files to the GitHub repository root
- `Vellum.py` (main file matching your current Streamlit deployment path)
- `app.py` (same app under Streamlit's default filename)
- `requirements.txt`

## Streamlit Community Cloud
When deploying, set **Main file path** to `Vellum.py`. If your app settings currently point to `Vellum.py`, keep that path.

## Gemini API
Create a key at https://aistudio.google.com/app/apikey and paste it into the sidebar after the app starts. Do not put API keys in GitHub source code.

## Security
This is a private-testing starter. For public customer access, implement server-side secrets, authentication, rate limits and usage controls. Never expose a shared owner API key.

## Notes
The app uses Google's `google-genai` Python SDK. Check current model availability, API pricing, quotas and terms. Multilingual MP3/WAV voice generation is not included yet. Always verify product claims before publishing.
