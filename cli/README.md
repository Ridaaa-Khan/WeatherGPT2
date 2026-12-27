# WeatherGPT CLI

Small Python terminal chatbot used to learn the core pattern: **live weather API + short docs + Gemini**.

It is not the web product. The full app lives in `client/`, `server/`, and `ML-model/`.

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Put `GEMINI_API_KEY` in `../.env` or `cli/.env`, then:

```bash
python main.py
```

Type a city, then questions such as `what's the weather` or `should I go out?`. Type `city London` to switch place, `quit` to exit.
