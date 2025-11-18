# Chat-Bot Backend

A FastAPI-based backend for streaming AI chat responses.

## Features
- FastAPI backend with streaming chat endpoint
- CORS enabled for frontend integration
- OpenAI-compatible API (via OpenRouter)

## Getting Started

### 1. Clone the repository
```sh
git clone <your-repo-url>
cd chat-bot
```

### 2. Set up the Python environment
```sh
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```sh
pip install -r requirements.txt
```

### 4. Environment Variables
Create a `.env` file in the project root. For API keys and environment variables, **contact [@prantobhowmik](mailto:bhowmikpranto@gmail.com)**.

Example `.env`:
```
OPENROUTER_API_KEY=your-key-here
OPENROUTER_API_URL=https://openrouter.ai/api/v1/
```

### 5. Run the server
```sh
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

### 6. API Usage
- Swagger docs: [http://localhost:8000/docs](http:localhost:8000/docs)
- POST `/api/chat` with JSON body:
  ```json
  {
    "messages": [
      {"role": "user", "content": "hi"}
    ]
  }
  ```
- For streaming, use the `/api/chat` endpoint and handle `text/event-stream` responses on the frontend.

---


## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

For keys and environment setup, contact **@prantobhowmik**.
