# SecureVault

Explore passphrase-based encryption for local text notes.

## Overview and existing setup

Local encrypted text vault using Web Crypto AES-GCM and PBKDF2. Prototype, not audited; do not rely on it for critical credentials.

## Run locally
Serve the repository with a static HTTP server, or open index.html for basic functionality. Use a modern browser in a secure context (HTTPS or localhost).

## Deploy on Vercel
Import this repository, select Other as the framework preset, leave build and install commands empty, and serve the repository root. No dependencies or environment variables are required.

## Scope
Browser-only prototype. No server, account system, shared database or cloud synchronization. Browser end-to-end tests and live deployment have not been performed.

## Technology stack

HTML, CSS, JavaScript, Web Crypto, AES-GCM and PBKDF2.

## System architecture

```mermaid
flowchart TD
    N0["Plaintext and passphrase"] --> N1
    N1["PBKDF2 key derivation"] --> N2
    N2["AES-GCM encryption"] --> N3
    N3["Local encrypted record"] --> N4
    N4["Passphrase-based decryption"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Enter test text and passphrase"] --> N1
    N1["Encrypt text"] --> N2
    N2["Store or view encrypted record"] --> N3
    N3["Supply the correct passphrase"] --> N4
    N4["Decrypt and verify original text"]
```

## How to use

1. Enter test text and passphrase.
2. Encrypt text.
3. Store or view encrypted record.
4. Supply the correct passphrase.
5. Decrypt and verify original text.

## Project structure

```text
securevault/
├── README.md
└── index.html
```

## Suggested verification checklist

- [ ] Encrypt and decrypt sample text with the same passphrase.
- [ ] Check incorrect passphrase does not recover plaintext.
- [ ] Do not use real credentials or sensitive content in this unaudited prototype.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/securevault) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)
