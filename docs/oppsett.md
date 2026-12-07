# Førstegangsoppsett (per maskin)

Stegene under gjøres én gang per ny maskin. Hopp over blokker for verktøy du ikke trenger.

For aktivering per terminalvindu, se [aktivering.md](aktivering.md).

## 1.1 Felles: `uv` og `pipx`

`uv` brukes til å styre Python-versjoner og virtuelle miljøer.

**Linux / WSL2:** På Ubuntu 24.04+ / Debian er system-Python «externally-managed», så `pip install uv` direkte fungerer ikke – bruk `pipx`:

> **Kjør i:** WSL2 Ubuntu (eller native Linux)

```bash
sudo apt install pipx        # hvis pipx ikke er installert
pipx install uv
pipx ensurepath              # legger ~/.local/bin på PATH
```

Restart shellet etter `pipx ensurepath` første gang.

**Windows:**

> **Kjør i:** PowerShell / CMD (Windows)

```powershell
winget install --id=astral-sh.uv
```

Alternativt: last ned fra <https://docs.astral.sh/uv/getting-started/installation/>.

**Oppgradering av `uv`:** `pipx install uv` og `winget install` er idempotente på "finnes/finnes ikke" – de oppgraderer *ikke* en eksisterende installasjon (`pipx install uv` melder `'uv' already seems to be installed. Not modifying...`). Bruk en av:

> **Kjør i:** Vilkårlig skall – forutsetter at `uv` finnes på PATH

```bash
uv self update                       # anbefalt – uv sin egen updater, plattform-agnostisk
```

Alternativt, hvis `uv self update` av en eller annen grunn feiler:

```bash
pipx upgrade uv                      # Linux/WSL2 (pipx-installasjon)
pipx install uv --force              # Linux/WSL2 (full reinstall)
winget upgrade --id=astral-sh.uv     # Windows (winget-installasjon)
```

## 1.2 Bildescoring

**a) ImageMagick (systemverktøy, utenfor uv):**

- **Windows:** Last ned installer fra <https://imagemagick.org/script/download.php#windows>. HEIC-dekoderen er innebygd.
- **Linux / WSL2:**

> **Kjør i:** WSL2 Ubuntu (eller native Linux)

```bash
sudo apt install imagemagick libheif-plugin-libde265
```

**HEIC på Linux krever HEVC-dekoderen** (`libheif-plugin-libde265`). Uten den melder ImageMagick likevel HEIC som lesbart (`magick -list format` viser `r--`), men konverteringen av bilder fra iPhone feiler med `Decoder plugin generated an error: Unspecified`. Sjekk at `libheif-libde265.so` ligger i `/usr/lib/x86_64-linux-gnu/libheif/plugins/` (funnet i WSL2 Ubuntu 2026-12-07, der bare AV1-pluginene var installert).

**b) Python-avhengigheter – ingen venv:**

Hvert script har avhengighetene sine i en header øverst i fila (PEP 723) og kjøres med `uv run scripts/<navn>.py`. uv lager et miljø per script i sin egen cache i hjemmemappa (`~/.cache/uv` på Linux, `%LOCALAPPDATA%\uv\cache` på Windows), så Windows og WSL2 får hvert sitt uten at noe ligger i prosjektmappa, og ingenting må aktiveres. Første kjøring av et script installerer pakkene. torch med pakkene rundt er flere GB på Linux (CUDA-versjonen fra PyPI), og uv deler de nedlastede pakkene mellom miljøene.

- **Python-versjon:** bildescoringen krever Python 3.11 (`pyiqa` trekker inn `numba`/`llvmlite`, som ikke lar seg løse på 3.12+). Det står i headeren, og uv laster ned riktig Python selv.
- **Låste versjoner:** scriptene med torch (`score_auto.py`, `score_ram.py`, `score_clip.py`, `scoring/brisque.py`, `scoring/musiq.py`) og `transcribe_audio.py` har en låsefil ved siden av seg (`<script>.py.lock`, laget med `uv lock --script`). Endres en versjon i headeren, kjør `uv lock --script scripts/<script>.py` og `uv run scripts/check_script_deps.py`, som sjekker at samme pakke har samme versjon i alle headerne og låsefilene.
- **recognize-anything (RAM)** hentes som zip-arkiv av en bestemt commit fra GitHub, så uv trenger ikke git.
- **opencv:** `pyiqa` og `facexlib` trekker inn `opencv-python-headless` og `opencv-python` ved siden av `opencv-contrib-python`. Alle tre skriver til samme `cv2`-mappe og er derfor låst til samme versjon i headeren.
- **transformers:** `pyiqa` krever 5.0 eller nyere, RAM krever under 4.41. Med eget miljø per script er det ingen konflikt.

De gamle venv-ene `.venv-win`, `.venv-linux` og `whisper-env` er slettet (2026-12-07).

**c) Google Drive-innlogging (for `fetch_images.py`):**

`fetch_images.py` kjøres med `uv run scripts/fetch_images.py` (eller via `uv run scripts/score_all.py --fetch`). Scriptet bruker OAuth med bare lesetilgang (`drive.readonly`):

- `secrets/credentials.json` – OAuth-klient av typen «Desktop app». Prosjektet bruker samme OAuth-klient som KodeWorks' dokumentprosjekt; kopier filen inn per maskin.
- `secrets/token.json` – skrives ved første innlogging, som åpner nettleseren for godkjenning. Kjør første gang selv: `uv run scripts/fetch_images.py --dry-run`. Fra WSL2 kan ikke scriptet åpne nettleseren selv: åpne lenken det skriver ut («Please visit this URL …») i nettleseren i Windows.

`secrets/` er git-ignorert og skal aldri committes.

**d) Modellvekter (lastes ned ved første kjøring):**

- **RAM+ (~2 GB):** `score_ram.py` laster ned automatisk til `~/.cache/ram/` ved første kjøring via `requests`.
- Vektene ligger i hjemmemappa på hver plattform, så de lastes ned én gang på Windows og én gang i WSL2.
- **MUSIQ (104 MB):** På Windows må denne lastes ned manuelt første gang – se [Kjente feil og fallbacks](referanse.md#kjente-feil-og-fallbacks).

## 1.3 Dokumentkonvertering

Pandoc er valgt konverteringsverktøy for docx/pptx/pdf. Alle PDF-konverteringer må støtte mermaid-diagrammer inline i Markdown; DOCX bør. Det krever tre systempakker: `pandoc`, **Node via nvm** + `mermaid-filter`, og TeX Live med xelatex (bare for PDF).

Node installeres via `nvm` (Node Version Manager) slik at Node-versjonen er eksplisitt versjonsstyrt og user-lokal – ikke bundet til systemets pakkebehandler.

**Windows (Chocolatey):**

> **Kjør i:** PowerShell (Windows, som administrator) – kjør `choco`-kommandoene her

```powershell
choco install pandoc
choco install nvm
```

Åpne deretter et **nytt** PowerShell- eller CMD-vindu (ikke admin) for at nvm skal være på PATH:

> **Kjør i:** PowerShell / CMD (Windows) – nytt vindu, uten admin

```powershell
nvm install lts
nvm use lts
npm install -g mermaid-filter
```

**For PDF-generering:** Installer TeX Live 2026 fra <https://tug.org/texlive/> (egen installer, ikke via choco).

**Linux / WSL2 (Ubuntu/Debian):**

> **Kjør i:** WSL2 Ubuntu (eller native Linux)

```bash
sudo apt install pandoc
sudo apt install texlive-xetex texlive-fonts-extra   # for PDF
```

Installer nvm ved å følge kommandoen fra README-en på <https://github.com/nvm-sh/nvm> (installskript-URL-en har versjonsnummer som endres – bruk den offisielle). Etter nvm-install, start nytt shell eller kjør `source ~/.bashrc`, deretter:

> **Kjør i:** WSL2 Ubuntu (eller native Linux) – nytt shell etter nvm-install

```bash
nvm install --lts
nvm use --lts
npm install -g mermaid-filter    # NB: ingen sudo – nvm er user-lokal
```

**NB nvm og `npm -g`:** Med nvm installeres alt user-lokalt under `~/.nvm/versions/node/<versjon>/`. Bruk aldri `sudo npm install -g` – det bryter PATH og lager skrive-tilgang-rot. `nvm use <versjon>` skifter aktiv Node globalt for terminalen.

**Chromium for mermaid-filter (kritisk på Node 24+):** `mermaid-filter` drar inn puppeteer 19, og install-hooken som skulle lastet ned Chromium hopper stille over på moderne Node. Uten Chromium feiler filteret med `spawn … chrome.exe ENOENT`. Se [Kjente feil og fallbacks](referanse.md#kjente-feil-og-fallbacks) for manuell nedlasting eller fallback til systeminstallert Chrome/Edge.

## 1.4 Transkribering (WSL2/Linux)

WhisperX kombinerer OpenAI Whisper med automatisk taler-separasjon (pyannote). Kjøres i **WSL2/Linux** – ikke Windows direkte. Alle kommandoer i denne seksjonen kjøres i WSL2-terminalen (eller native Linux).

**a) WhisperX – ingen venv:**

`scripts/transcribe_audio.py` har WhisperX (3.8.6, Python 3.12) i headeren og en låsefil ved siden av seg. `uv run scripts/transcribe_audio.py` installerer WhisperX første gang og legger `whisperx`-kommandoen i PATH for scriptet. Den gamle `whisper-env/` er slettet.

**b) HuggingFace-konto og token:**

- Opprett konto på [huggingface.co](https://huggingface.co)
- Gå til [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) og generer et **read**-token
- Legg tokenet i miljøvariabelen (helst i `~/.bashrc` for permanent effekt):

> **Kjør i:** WSL2 Ubuntu (eller native Linux)

```bash
export HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxx
```

**c) Godta brukervilkår for tre pyannote-modeller:**

Logg inn på HuggingFace og klikk **"Agree and access repository"** på disse tre sidene:

| Modell | URL |
|---|---|
| `pyannote/segmentation-3.0` | <https://huggingface.co/pyannote/segmentation-3.0> |
| `pyannote/speaker-diarization-3.1` | <https://huggingface.co/pyannote/speaker-diarization-3.1> |
| `pyannote/embedding` | <https://huggingface.co/pyannote/embedding> |

Uten disse tillatelsene feiler diariseringssteget med en autentiseringsfeil.
