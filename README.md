# Life Insurance Calculator

A browser-based TypeScript calculator for assurance and annuity expected present values (EPVs) and fair annual premiums on the AM92 mortality basis. It uses the original `lifetable.txt` and does not need Python, Streamlit, or an API.

## Run locally

With Node.js 22.12 or newer:

```sh
npm ci
npm run dev
```

Open the local URL printed by Vite. Run `npm test` for calculation tests or `npm run build` to generate the static site in `dist/`. Run `npm run preview` to serve that build locally.

The lifetable calculator preserves the original convention of counting annuity payments only when death occurs within the contract term. The joint-contract page solves for one EPV given the other three. The original Python scripts, including the legacy Streamlit entry point, remain available separately.

## Deploy to Vercel

Import the repository with its root directory unchanged. `vercel.json` configures the Vite preset, installs with `npm ci`, and publishes `dist/` after `npm run build`. `requirements.txt` is only for the legacy Python scripts.
