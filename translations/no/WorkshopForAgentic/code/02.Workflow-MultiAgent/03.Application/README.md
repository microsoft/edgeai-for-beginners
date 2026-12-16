# Podcast-applikasjon

En konsollapplikasjon for å generere podkastmanus ved hjelp av AI-agenter.

## Bruk

```bash
python podcast_app.py
```

## Arbeidsflyt

1. **Velkommen** - Applikasjonen ønsker brukeren velkommen
2. **Emne** - Brukeren oppgir et emne for podkasten
3. **Søkeagent** - Søker etter relevant informasjon
4. **Agent for manusgenerering** - Lager et podkastmanus
5. **Gjennomgang** - Brukeren gjennomgår og godkjenner/avviser manuset
6. **Lagre** - Godkjent manus lagres i `podcast.txt`

## Krav

- Python 3.11+ og pakkene i `code/Installations/requirements.txt`
- Ollama-modellen og miljøkonfigurasjonen beskrevet i workshoppens README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->