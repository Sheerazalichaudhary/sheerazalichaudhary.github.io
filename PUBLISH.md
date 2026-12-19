# Publishing to GitHub Pages

Your site is already live at <https://sheerazalichaudhary.github.io/>, now running the new design (deployed 2026-12-19; the old one is the git tag `old-design-backup`). Free, permanently — GitHub Pages
costs nothing for a public repository.

**No terminal needed.** GitHub Desktop does all of it by clicking, and it installs
Git for you along the way.

---

## What gets uploaded

**14 MB — 284 files.** Not your artwork.

Your folder holds about 345 MB of original posters and brand files. None of it is
uploaded, because none of it is needed: every piece already has a small optimized
copy in `assets/img/`, and that is what the pages load. `.gitignore` handles this
automatically — you never have to sort or move anything.

Each new poster adds roughly **85 KB** to the upload, not the 2.5 MB original.
Hundreds more would still leave you far under GitHub's ~1 GB limit.

---

## Setup — once

### 1. Install GitHub Desktop

<https://desktop.github.com> → install → **Sign in to GitHub.com**. It opens your
browser to authorise. This also installs Git, so nothing else is needed.

### 2. Get a copy of your repository

**File → Clone repository → GitHub.com** tab → pick
**`sheerazalichaudhary.github.io`**.

For "Local path" choose somewhere temporary, like your Desktop. Click **Clone**.

You now have a folder called `sheerazalichaudhary.github.io` containing your
**old** site.

### 3. Turn your real portfolio folder into the repository

This is the step that saves you trouble forever: instead of keeping two folders in
sync, your working folder becomes the thing you publish from.

1. Open the cloned folder from step 2.
2. Turn on hidden files: **View → Show → Hidden items** in File Explorer.
3. You will see a folder named **`.git`**. **Move** it (cut and paste) into
   `D:\Sheraz Ali\Practice\My Portfolio Website`.
4. Delete the leftover cloned folder — you don't need it.

Your portfolio folder is now the repository. The temporary clone was only ever a
way to fetch that `.git` folder.

### 4. Point GitHub Desktop at it

**File → Add local repository** → choose
`D:\Sheraz Ali\Practice\My Portfolio Website` → **Add repository**.

GitHub Desktop will show a long list of changes: your 284 new files added, and the
old site's files removed. That is exactly right — this one commit swaps the site
over.

**It will not list your posters or brand folders.** If you see `Posters/` or
`Brand Identities/` in that list, stop and tell me — it would mean `.gitignore`
didn't come through.

---

## Publish

In GitHub Desktop:

1. Bottom left, in the **Summary** box, type: `New portfolio: 103 pieces`
2. Click **Commit to main** (it may say `master` — either is fine).
3. Top bar, click **Push origin**.

Uploading 14 MB takes a minute or two.

Then wait **1–3 minutes** and open <https://sheerazalichaudhary.github.io/>.
Still seeing the old design? Hard-refresh with **Ctrl + Shift + R** — browsers
cache the old page aggressively.

> Your original site stays in `_original-backup/` locally. After this it is no
> longer on GitHub, so keep that folder.

---

## Every time you add work from now on

1. Drop the new artwork in `Posters/`, `Reel Covers/`, `Thumbanails/`, or a new
   folder inside `Brand Identities/`.
2. Run the build (see below).
3. Open GitHub Desktop — it lists what changed. Type a short summary, click
   **Commit**, then **Push origin**.

That's it. No setup, no commands.

### Running the build

The build resizes and compresses the new images and regenerates the pages. It
needs Python with Pillow. To check whether you have them, open PowerShell and run
these **one line at a time**:

```powershell
python --version
python -m pip install pillow
```

Then, to build — the `cd` line first, so it runs in the right folder:

```powershell
cd "D:\Sheraz Ali\Practice\My Portfolio Website"
python build.py
```

If `python` isn't recognised, install it from <https://www.python.org/downloads/>
and **tick "Add python.exe to PATH"** on the first screen of the installer.

Until that works, send me the new files and I'll build it for you.

---

## If something goes wrong

**GitHub Desktop lists `Posters/` or other artwork as changes** — `.gitignore`
is missing from the folder. Tell me and I'll resend it. Don't commit without it,
or you'll push 345 MB.

**"Push origin" is greyed out** — commit first. The Push button only becomes
active once there is a commit waiting.

**The push works but the site doesn't change** — check GitHub → your repo →
**Settings → Pages**, and confirm the branch it builds from matches the branch you
committed to.

**A page looks unstyled, or images are missing live but fine locally** — check
`.nojekyll` reached the repo. Without it, GitHub tries to process the site as a
Jekyll blog and skips files beginning with an underscore.

**You'd rather use the terminal after all** — then it's Git for Windows
(<https://git-scm.com/download/win>), and run the commands **one line at a time**,
starting with `cd "D:\Sheraz Ali\Practice\My Portfolio Website"`. Pasting several
lines at once makes PowerShell run them joined together, which is what produced
`git ls-remote --symref origin HEADgit add .` last time.
