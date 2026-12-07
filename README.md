# DESKLOOM — Affiliate Content Studio

**Status (7. Dezember 2026):** Das Projekt wurde erstellt. Der kommerzielle Live-Betrieb ist NICHT aktiviert. Es gibt noch keine Partner-IDs, Verkäufe, Werbekonten oder Auszahlungen.

## Inhalt
- Responsive deutsche Website mit eigenem Design, 10 ausführlichen Setup-Ratgebern, Setup-Finder, 2 überprüften Herstellerlinks und transparenten Empfehlungen. Keine vorgetäuschten Tests, Preise oder Rankings.
- 10 originelle Pinterest-Motive (1000 × 1500 PNG): `data/pins.json` + `python scripts/render_pins.py`.
- Offizieller Pinterest-v5-Publisher: `python scripts/publish.py` als Dry Run, `--live` nur nach ausdrücklicher Freigabe und Freischaltung.
- Vorsichtige Automation: höchstens 1 Pin pro Dienstag und Freitag, keine Wiederholungen, danach automatischer Stopp.
- Datenschutzzurückhaltende Website: Systemschriften, keine eingebundenen Tracking-Tools, keine Cookies durch eigene Skripte. Hosting-Anbieter-Logs müssen im Datenschutztext berücksichtigt werden.
- CI-Tests und offener Quellcode, eigene Datei `data/affiliate.json` für später legitim erworbene Partnerlinks.

## Lokal ausprobieren
```bash
python -m http.server 8000
# Browser: http://localhost:8000
python -m pip install "Pillow>=11,<13"
python scripts/render_pins.py
python -m unittest discover -s tests -v
python scripts/publish.py
```

## Einmalige Freigaben vor kommerziellem Live-Start
1. Auf `rechtliches.html` vollständiges Impressum, eine echte Datenschutzerklärung und alle gegebenenfalls erforderlichen Angaben ergänzen. Gewerbe-/Steuerfragen in Deutschland abklären. **Nicht öffentlich als Affiliate-Seite betreiben, bevor diese Anforderungen erfüllt sind.**
2. Bei einem rechtmäßigen Affiliate-Partnerprogramm anmelden, Partnerfreigabe und Zahlungsdaten/KYC bestätigen. Die Programme können eigene Vorgaben für die Bewerbung und Werbemittel haben. Echte Affiliate-URLs pro Produkt in `data/affiliate.json` eintragen. Kommerzielle Links werden direkt am jeweiligen Button als Werbung angezeigt. Bei Amazon zusätzlich die vorgeschriebene Partnererklärung ergänzen.
3. Site auf einem Host veröffentlichen, dessen kostenloser Tarif kommerzielle Nutzung erlaubt (laut Netlify: Netlify Free). Vercel Hobby verbietet kommerzielle Affiliate-Seiten laut eigenen Nutzungsbedingungen. Sobald alle rechtlichen Angaben korrekt sind: `noindex` in HTML und Disallow in `robots.txt` entfernen.
4. Pinterest-Business-Konto und **offizielle Pinterest Standard API Freigabe** erlangen. Test-/Trial-Zugriff kann keine Produktionspins veröffentlichen.
5. In GitHub unter Settings → Secrets and variables → Actions:
   - **Secrets**: `DESKLOOM_SITE_URL` (HTTPS Site-URL), `PINTEREST_ACCESS_TOKEN`, `PINTEREST_BOARD_ID` (numerische ID).
   - **Variables**: `DESKLOOM_LEGAL_APPROVED = true`, `DESKLOOM_PUBLISHING_ENABLED = true`.
6. Vor dem ersten Live-Pin noch einmal Links, Bilder, Werbekennzeichnung, Website-Status und Programmbedingungen prüfen. Dann über Actions → DESKLOOM | Pinterest (opt-in) → Run workflow einen einzelnen Pin testen.
7. Später neue eigenständige Ratgeber ergänzen und anhand tatsächlicher Klicks und Verkäufe optimieren, statt automatisiert Spam zu wiederholen.

## Recherchierte Quellen
- Pinterest: https://policy.pinterest.com/de/commercial-and-branded-content-guidelines
- Pinterest Community Regeln: https://policy.pinterest.com/en/community-guidelines
- Pinterest API: https://developers.pinterest.com/docs/work-with-organic-content-and-users/create-boards-and-pins/
- Logitech G305: https://support.logi.com/hc/de-at/articles/360023303254-G305-LIGHTSPEED-Wireless-Gaming-Mouse-Technical-Specifications
- Elgato Wave Neo: https://help.elgato.com/hc/de/articles/25631996195981-Elgato-Wave-Neo-Technische-Spezifikationen
- Werbekennzeichnung: https://www.die-medienanstalten.de
- Netlify Free: https://www.netlify.com/blog/introducing-netlify-free-plan/
- Vercel Terms: https://vercel.com/legal/terms

**Keine Ertragsgarantie. Keine fremden Projekte wurden verändert.**
