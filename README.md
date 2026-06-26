# AI Assistant

A comprehensive AI Assistant built with FastAPI, LangChain, and OpenAI/Claude integration.

## Features

- 🤖 Multi-AI Model Support (OpenAI GPT-4, Claude, Llama)
- 💬 Conversational Interface with Memory
- 🔄 Context-Aware Responses
- 📝 Message History & Persistence
- 🔒 API Key Management
- 🚀 FastAPI REST API
- 🐳 Docker Support
- 📚 LangChain Integration
- ⚙️ Configurable Settings

## Quick Start

### Prerequisites

- Python 3.9+
- pip or conda
- OpenAI API Key (or Claude API Key)

### Installation

```bash
# Clone the repository
git clone https://github.com/anandha-sys/ai-assistant.git
cd ai-assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

1. Copy `.env.example` to `.env`
2. Add your API keys:

```env
OPENAI_API_KEY=your_openai_key
CLAUDE_API_KEY=your_claude_key
AI_MODEL=gpt-4
DEBUG=true
```

### Running the Assistant

```bash
# Start the API server
python -m uvicorn app.main:app --reload

# Or run the CLI
python -m app.cli
```

Server will be available at `http://localhost:8000`

## API Endpoints

### Chat Endpoint

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, how are you?"}'
```

### Clear History

```bash
curl -X POST http://localhost:8000/api/clear-history
```

### Get History

```bash
curl -X GET http://localhost:8000/api/history
```

## Project Structure

```
ai-assistant/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── cli.py               # CLI interface
│   ├── config.py            # Configuration
│   ├── models/
│   │   └── schemas.py       # Pydantic models
│   ├── services/
│   │   ├── __init__.py
│   │   └── ai_service.py    # AI logic
│   └── routers/
│       ├── __init__.py
│       └── chat.py          # Chat routes
├── tests/
│   ├── __init__.py
│   └── test_chat.py         # Tests
├── .env.example             # Environment template
├── requirements.txt         # Dependencies
├── Dockerfile               # Docker config
├── docker-compose.yml       # Docker compose
└── README.md                # This file
```

## Usage Examples

### Python Script

```python
from app.services.ai_service import AIAssistant

assistant = AIAssistant(model="gpt-4")
response = assistant.chat("What is machine learning?")
print(response)
```

### Using the API

```python
import requests

response = requests.post(
    "http://localhost:8000/api/chat",
    json={"message": "Tell me about AI", "model": "gpt-4"}
)
print(response.json())
```

## Docker Deployment

```bash
# Build and run with Docker
docker-compose up --build

# Access at http://localhost:8000
```

## Configuration Options

| Variable | Default | Description |
|----------|---------|-------------|
| OPENAI_API_KEY | - | OpenAI API key |
| CLAUDE_API_KEY | - | Anthropic Claude API key |
| AI_MODEL | gpt-4 | Default AI model to use |
| DEBUG | false | Enable debug mode |
| MAX_HISTORY | 50 | Maximum conversation history |
| TEMPERATURE | 0.7 | AI response creativity |

## Advanced Features

### Custom System Prompts

```python
assistant = AIAssistant(
    model="gpt-4",
    system_prompt="You are a helpful coding assistant."
)
```

### Memory Management

```python
# Clear conversation history
assistant.clear_history()

# Get conversation history
history = assistant.get_history()
```

### Multiple Models

Switch between different AI models:

```python
assistant.set_model("claude-3-sonnet")
response = assistant.chat("Hello")
```

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open a GitHub issue.

## Roadmap

- [ ] Web UI with React
- [ ] Database persistence
- [ ] User authentication
- [ ] Rate limiting
- [ ] Advanced caching
- [ ] Multi-language support
- [ ] Voice input/output
- [ ] Plugin system
