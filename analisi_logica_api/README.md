# Analisi Logica API

A FastAPI-based REST API for Italian sentence grammatical analysis (Analisi Logica).

## Features

- **Complete Analisi Logica**: Identifies subjects, predicates, complements, attributes, and conjunctions
- **Implied Subject Detection**: Automatically detects implied subjects based on verb conjugation
- **Multiple Complement Types**: Recognizes 20+ types of complements
- **Batch Processing**: Analyze multiple sentences in one request
- **Italian Descriptions**: All categories come with Italian explanations
- **Docker Support**: Easy deployment with Docker/Docker Compose

## Grammatical Categories Supported

### Core Elements
- **SOGGETTO** (Subject) - explicit and implied
- **PREDICATO VERBALE** (Verbal Predicate)
- **PREDICATO NOMINALE** (Nominal Predicate)

### Complements
- COMPLEMENTO OGGETTO (Direct Object)
- COMPLEMENTO DI TERMINE (Indirect Object)
- COMPLEMENTO DI SPECIFICAZIONE (Specification)
- COMPLEMENTO DI TEMPO DETERMINATO (Time - Determined)
- COMPLEMENTO DI TEMPO CONTINUATO (Time - Continuous)
- COMPLEMENTO DI STATO IN LUOGO (Place - State)
- COMPLEMENTO DI MOTO A LUOGO (Place - Motion To)
- COMPLEMENTO DI MOTO DA LUOGO (Place - Motion From)
- COMPLEMENTO DI MODO O MANIERA (Manner)
- COMPLEMENTO DI MEZZO (Means)
- COMPLEMENTO DI CAUSA (Cause)
- COMPLEMENTO DI FINE (Purpose)
- COMPLEMENTO DI COMPAGNIA (Company)
- COMPLEMENTO DI UNIONE (Union)
- COMPLEMENTO DI AGENTE (Agent)
- COMPLEMENTO DI CAUSA EFFICIENTE (Efficient Cause)
- And more...

### Other Elements
- **ATTRIBUTO** (Attribute)
- **APPOSIZIONE** (Apposition)
- **CONGIUNZIONE** (Conjunction)

## Quick Start

### Option 1: Local Setup

```bash
# Clone and enter directory
cd analisi_logica_api

# Run setup script
./setup.sh

# Activate virtual environment
source venv/bin/activate

# Start the server
uvicorn app.main:app --reload
```

### Option 2: Docker

```bash
# Build and run with Docker Compose
docker-compose up --build

# Or build manually
docker build -t analisi-logica-api .
docker run -p 8000:8000 analisi-logica-api
```

## API Endpoints

### Health Check

```bash
GET /health
```

Response:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "model_loaded": true
}
```

### Analyze Sentence

```bash
POST /analyze
Content-Type: application/json

{
  "text": "Oggi il gatto mangia il pesce velocemente."
}
```

Response:
```json
{
  "original_text": "Oggi il gatto mangia il pesce velocemente.",
  "analysis": [
    {
      "text": "Oggi",
      "category": "COMPLEMENTO DI TEMPO DETERMINATO",
      "description": "indica il momento o l'epoca in cui si attua l'azione espressa dal predicato verbale."
    },
    {
      "text": "il gatto",
      "category": "SOGGETTO",
      "description": "indica la persona, animale o cosa che compie o subisce l'azione..."
    },
    {
      "text": "mangia",
      "category": "PREDICATO VERBALE",
      "description": "indica l'azione compiuta o subita dal soggetto..."
    },
    {
      "text": "il pesce",
      "category": "COMPLEMENTO OGGETTO",
      "description": "indica la persona, l'animale o la cosa su cui cade direttamente l'azione..."
    },
    {
      "text": "velocemente",
      "category": "COMPLEMENTO DI MODO O MANIERA",
      "description": "indica il modo in cui si svolge l'azione espressa dal predicato verbale..."
    }
  ]
}
```

### Batch Analysis

```bash
POST /analyze/batch
Content-Type: application/json

[
  {"text": "Il cane corre."},
  {"text": "La casa è grande."}
]
```

### Get Categories

```bash
GET /categories
```

Returns all available grammatical categories with descriptions.

## WordPress Integration

### PHP Example

```php
<?php
function analisi_logica_analyze($text) {
    $api_url = 'http://your-api-server:8000/analyze';

    $response = wp_remote_post($api_url, array(
        'headers' => array('Content-Type' => 'application/json'),
        'body' => json_encode(array('text' => $text)),
        'timeout' => 30
    ));

    if (is_wp_error($response)) {
        return array('error' => $response->get_error_message());
    }

    return json_decode(wp_remote_retrieve_body($response), true);
}
```

### JavaScript/AJAX Example

```javascript
async function analyzeText(text) {
    const response = await fetch('http://your-api-server:8000/analyze', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: text })
    });

    return await response.json();
}
```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `HOST` | Server host | `0.0.0.0` |
| `PORT` | Server port | `8000` |
| `CORS_ORIGINS` | Allowed CORS origins | `*` |
| `SPACY_MODEL` | spaCy model to use | `it_core_news_lg` |
| `LOG_LEVEL` | Logging level | `INFO` |

### spaCy Models

- `it_core_news_sm` - Small (faster, less accurate)
- `it_core_news_md` - Medium (balanced)
- `it_core_news_lg` - Large (slower, more accurate) **[Recommended]**

## Development

### Running Tests

```bash
# Activate virtual environment
source venv/bin/activate

# Run tests
pytest tests/ -v
```

### API Documentation

When running, interactive documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Architecture

```
analisi_logica_api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── analyzer.py          # Core NLP analysis logic
│   ├── grammar_definitions.py # Italian grammar categories
│   └── schemas.py           # Pydantic models
├── tests/
│   ├── __init__.py
│   └── test_api.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── setup.sh
└── README.md
```

## How It Works

1. **Text Preprocessing**: Cleans and normalizes input text
2. **spaCy Processing**: Uses Italian NLP model for:
   - Tokenization
   - Part-of-Speech (POS) tagging
   - Dependency parsing
   - Named Entity Recognition
3. **Grammar Mapping**: Custom rules map spaCy output to Italian grammar categories
4. **Implied Subject Detection**: Analyzes verb morphology to detect implied subjects
5. **Response Generation**: Formats results with Italian descriptions

## Limitations

- Analysis accuracy depends on spaCy's Italian model
- Complex nested sentences may not be perfectly analyzed
- Some ambiguous constructions require context that NLP may miss
- Regional or dialectal Italian may not be recognized

## License

MIT License
