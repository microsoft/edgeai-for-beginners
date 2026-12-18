# Podcast-applikation

En konsolapplikation til generering af podcastmanuskripter ved hjælp af AI-agenter.

## Brug

```bash
python podcast_app.py
```

## Arbejdsgang

1. **Velkommen** - Programmet hilser på brugeren
2. **Emneinput** - Brugeren angiver et emne til podcasten
3. **Søgeagent** - Søger efter relevant information
4. **Agent til generering af manuskript** - Opretter et podcastmanuskript
5. **Gennemgang** - Brugeren gennemgår og godkender/afviser manuskriptet
6. **Gem** - Det godkendte manuskript gemmes i `podcast.txt`

## Krav

- Python 3.11+ og pakkerne i `code/Installations/requirements.txt`
- Ollama-modellen og miljøkonfigurationen beskrevet i workshop-README-filen

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->