# Aktivering (per nytt terminalvindu)

Python-scriptene trenger ingen aktivering: de kjøres med `uv run scripts/<navn>.py`. Det som gjenstår per terminalvindu, står under.

For førstegangsoppsett, se [oppsett.md](oppsett.md).

## 2.1 Bildescoring

Ingen aktivering. Scriptene kjøres med `uv run scripts/<navn>.py`, og uv velger miljøet ut fra headeren i scriptet (se [oppsett.md § 1.2 b](oppsett.md#12-bildescoring)). Det samme gjelder på Windows (Git Bash) og Linux/WSL2.

## 2.2 Transkribering

Ingen aktivering. `HF_TOKEN` må være satt:

> **Kjør i:** WSL2 Ubuntu (eller native Linux)

```bash
export HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxx   # kun hvis ikke i ~/.bashrc
```

## 2.3 Dokumentkonvertering

Pandoc trenger ikke aktivering – kommandoene er systeminstallert. Ved behov for spesifikk Node-versjon:

> **Kjør i:** Vilkårlig skall (Windows PowerShell/Git Bash eller Linux bash) – syntaks varierer

```bash
# nvm-sh (Linux/WSL2 og Git Bash med nvm-sh):
nvm use --lts

# nvm-windows (choco-installasjonen på Windows):
nvm use lts
```

## 2.4 Analyseverktøy

Ingen aktivering nødvendig. Scriptene kjøres med `uv run scripts/<navn>.py`, og avhengighetene står i headeren øverst i scriptet. Script uten header bruker bare standardbiblioteket.
