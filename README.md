# YouTube Video Summariser with Timestamps

A FastAPI service that turns a YouTube URL into a short Russian summary with timestamps. It fetches the video's captions, keeps the start time of each segment, and sends the timestamped transcript to the DeepSeek `deepseek-flash` model.

## Swagger demo

**Request.** Paste a YouTube URL into `POST /api/videos/summary` and select **Execute**.

![Swagger UI with the summary endpoint open and a YouTube URL entered in the JSON request body](docs/screenshots/swagger-request.png)

**Response.** The live request returned `200 OK` with a Russian summary and timestamp ranges in the `summary` field.

![Swagger UI showing the HTTP 200 JSON response with a Russian summary and timestamp ranges](docs/screenshots/swagger-response.png)

## Run locally

Use Python 3.12 and a DeepSeek API key. The service needs network access to YouTube and DeepSeek. Run these commands from the project directory.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Create a `.env` file in the project directory and replace the placeholder with your key.

```dotenv
DEEPSEEK_API_KEY=your_deepseek_api_key
```

The project loads the tokenizer from `app/service/local/`. If `tokenizer.json` and `tokenizer_config.json` are missing, get both files from the official [DeepSeek tokenizer archive](https://cdn.deepseek.com/api-docs/deepseek_v4_tokenizer.zip).

```bash
archive=$(mktemp)
curl -fsSL 'https://cdn.deepseek.com/api-docs/deepseek_v4_tokenizer.zip' -o "$archive"
unzip -j "$archive" '*/tokenizer.json' '*/tokenizer_config.json' -d app/service/local
rm -f "$archive"
```

```bash
python -m uvicorn app.main:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs) to send requests from your browser or inspect the [OpenAPI schema](http://127.0.0.1:8000/openapi.json).

## Summarise a video

Send `POST /api/videos/summary` with a JSON body containing `youtube_url`. The URL may use YouTube's watch, short-link, Shorts, embed, or live format. A usable caption track must be available to the service.

### cURL

```bash
curl -sS -X POST 'http://127.0.0.1:8000/api/videos/summary' \
  -H 'Content-Type: application/json' \
  --data '{"youtube_url":"https://www.youtube.com/watch?v=6gOvvOXaARA"}'
```

### Swagger UI

Open **POST /api/videos/summary**, select **Try it out**, paste this body, and select **Execute**.

```json
{
  "youtube_url": "https://youtu.be/6gOvvOXaARA"
}
```

### Example response (`200 OK`)

The response contains one `summary` string. Timestamps are included in the generated text. This example illustrates the response format. The wording and timestamps can vary per request.

```json
{
  "summary": "- [00:00] Автор объясняет, как бы начала путь в AI-инженерию сегодня.\n- [02:10] Рекомендует освоить Python и основы работы с моделями.\n- [07:40] Предлагает закрепить знания на законченном учебном проекте."
}
```

### Example validation error (`422 Unprocessable Entity`)

```bash
curl -sS -X POST 'http://127.0.0.1:8000/api/videos/summary' \
  -H 'Content-Type: application/json' \
  --data '{}'
```

```json
{
  "detail": [
    {
      "type": "missing",
      "loc": ["body", "youtube_url"],
      "msg": "Field required",
      "input": {}
    }
  ]
}
```

The current endpoint returns `500 Internal Server Error` if the URL cannot be parsed, captions cannot be retrieved, the prompt exceeds the local token budget, or DeepSeek fails. For local debugging, check the Uvicorn log, the caption availability for the chosen video, and whether `DEEPSEEK_API_KEY` is set.

## How it works

| Module | Responsibility |
| --- | --- |
| [`app/api/routes.py`](app/api/routes.py) | Defines the HTTP endpoint and delegates to the processor. |
| [`app/processor/processor.py`](app/processor/processor.py) | Extracts the video ID, maps caption segments, checks the prompt budget, and returns the model's summary. |
| [`app/prompt_builder/builder.py`](app/prompt_builder/builder.py) | Formats each segment with its start time and asks the model for a timestamped summary. |
| [`app/service/external/`](app/service/external/) | Retrieves YouTube captions and calls the DeepSeek API. |
| [`app/service/local/tokenizer.py`](app/service/local/tokenizer.py) | Counts prompt tokens locally and checks the budget before the DeepSeek call. |

The current implementation sends the transcript in one prompt when it fits the local token budget. It rejects transcripts over that budget. The API sends the captions to DeepSeek to generate the summary.
