# Adarsh Srinivasan: portfolio

Two folders, one repo:

| Folder | Goes to | What it does |
|---|---|---|
| `site/` | **Vercel** | The real portfolio: `index.html`, `resume.pdf`, `vercel.json` (sends old `/about/`, `/projects/`, `/contact/` and the old resume path to the right place). |
| `redirect/` | **Render** (your existing service) | A ~60-line Python server that sends everyone from `adarsh-portfolio-587e.onrender.com` to the Vercel site. No dependencies. |

The link you already shared keeps working, and visitors land on the fast Vercel site.

---

## Step 1: Put this folder on GitHub

1. On GitHub, create a new **empty** repo, e.g. `portfolio` (no README).
2. In this folder:
   ```
   git init
   git add .
   git commit -m "New portfolio site and Render redirect"
   git branch -M main
   git remote add origin https://github.com/AdarshSrinivasan1310/portfolio.git
   git push -u origin main
   ```

## Step 2: Deploy the site on Vercel

1. Go to vercel.com → sign in with GitHub → **Add New… → Project** → import `portfolio`.
2. **Root Directory:** click *Edit* and choose `site`.
3. Framework preset: **Other**. Leave build and output settings empty.
4. **Deploy.**
5. Project → **Settings → Domains**: rename the free domain to something clean, e.g. `adarsh-srinivasan.vercel.app`.
   Copy the final address: you need it in step 3.

## Step 3: Turn the Render service into the redirect

In the Render dashboard, open **adarsh-portfolio-587e**:

1. **Settings → Build & Deploy → Repository:** switch it to the new `portfolio` repo, branch `main`.
2. **Root Directory:** `redirect`
3. **Build Command:** `pip install -r requirements.txt`
4. **Start Command:** `python app.py`
5. **Environment → Add variable:** `TARGET_URL` = your Vercel address from step 2, e.g. `https://adarsh-srinivasan.vercel.app` (no slash at the end).
6. **Manual Deploy → Deploy latest commit.**

Check it: open `https://adarsh-portfolio-587e.onrender.com/` and you should land on the Vercel site.
`https://adarsh-portfolio-587e.onrender.com/healthz` should show `ok`.

> If Render won't let you change the repository on this service, you can't keep the same URL by creating a new one
> (the `-587e` part is random). In that case, find the repo the service is already connected to
> (shown under Settings), and replace its contents with the `redirect/` files instead.

## Step 4: Keep Render awake (so the redirect is instant)

Free Render services sleep after 15 minutes without visits, and the first visitor waits ~30–60 s.

1. Sign up free at uptimerobot.com (or cron-job.org).
2. New monitor → **HTTP(s)** → URL `https://adarsh-portfolio-587e.onrender.com/healthz` → every **5 minutes**.

One always-on service uses ~730 of Render's 750 free hours a month, so it fits.

## Later

- **Updating the site:** edit `site/index.html` (or swap `site/resume.pdf`), commit, push. Vercel redeploys by itself in about 30 seconds. Render needs no changes.
- **Resume and LinkedIn:** use the Vercel address (or a custom domain) from now on, not the Render one.
- **Custom domain (optional, ~₹800–1,000/yr):** buy e.g. `adarshs.dev`, add it in Vercel → Settings → Domains, then point `TARGET_URL` on Render at it.
