# securevault

Local encrypted text vault using Web Crypto AES-GCM and PBKDF2. Prototype, not audited; do not rely on it for critical credentials.

## Run locally
Serve the repository with a static HTTP server, or open index.html for basic functionality. SecureVault and DevArena require a modern browser and secure context (HTTPS or localhost).

## Deploy on Vercel
Import this repository, select Other as the framework preset, leave build and install commands empty, and serve the repository root. No dependencies or environment variables are required.

## Scope
Browser-only prototype. No server, account system, shared database or cloud synchronization. Browser end-to-end tests and live deployment have not been performed.
