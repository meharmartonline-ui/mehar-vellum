MEHAR VELLUM — AI Intelligence & Creative Studio
A mobile-friendly static web app starter for GitHub Pages. It includes:
Product photo analysis and product marketing package generation
Product descriptions, highlights, titles, ad copy, Reels/TikTok scripts and Daraz/SEO content
Strict rules against inventing price, brand, warranty, material, size, weight or specifications
Creative writing for stories, video scripts, wedding songs and Qawwali lyrics
Gemini-powered chat assistant
Browser Read Aloud using voices installed on the user's device
Copy and TXT download controls
Run locally
Open index.html in a modern browser. For AI features, add your own Gemini API key in API Settings.
Deploy with GitHub Pages (Android-friendly)
Create a new public GitHub repository named mehar-vellum.
Upload index.html and README.md to the repository root.
Open Settings → Pages.
Under Build and deployment, choose Deploy from a branch.
Select branch main and folder / (root), then Save.
Wait for GitHub Pages to publish the site.
Gemini API key
Create a key at https://aistudio.google.com/app/apikey and enter it in the app's API Settings. The key is kept only in page memory and is cleared when the page is refreshed.
Security warning: This is a front-end prototype. The browser sends the key directly to Google's Gemini API. Never embed a private/shared API key in source code or publish it in GitHub. Do not use this direct-browser design as a public customer-facing service with your own paid key. For a real public business product, add a secure backend/serverless function that stores the API key as a server secret and enforces authentication, rate limits and usage limits.
Model
The default model is gemini-2.5-flash. If it is unavailable for your account, select another model shown in the app or update the model list to one currently supported by your Google AI Studio account.
Limitations
Read Aloud uses browser/device voices; voice quality and Sindhi/Urdu language support depend on installed voices.
This version does not clone voices or generate downloadable MP3/WAV audio.
AI outputs must be checked before publishing, especially specifications and claims.
Check Google's current API pricing, quotas, availability and terms.
