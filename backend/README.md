# Error Log Analysis Backend

A FastAPI-based backend service that analyzes error logs using AI (OpenAI GPT) and provides structured explanations, fixes, and categorization.

## Features

- **AI-Powered Analysis**: Uses OpenAI GPT to analyze error logs
- **Structured Responses**: Returns explanation, fix, and category for each log
- **RESTful API**: Clean FastAPI endpoints with proper validation
- **CORS Support**: Ready for frontend integration
- **Modular Architecture**: Separated concerns with routers, services, and schemas
- **Error Handling**: Comprehensive error handling and logging

## Project Structure

```
backend/
├── app/
│   ├── main.py             # FastAPI application entry point
│   ├── config.py           # Environment configuration
│   ├── database.py         # Database connection (placeholder)
│   ├── routers/            # API route definitions
│   │   └── logs.py         # Log analysis endpoints
│   ├── services/           # Business logic
│   │   └── ai_service.py   # AI integration service
│   └── schemas/            # Pydantic models
│       └── log_schema.py   # Request/response schemas
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Setup Instructions

### 1. Prerequisites

- Python 3.10 or higher
- OpenAI API key

### 2. Installation

1. Clone the repository and navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Environment Configuration

Create a `.env` file in the backend directory with the following variables:

```env
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Database Configuration (for future use)
DATABASE_URL=postgresql://user:password@localhost:5432/error_logs_db

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS Configuration
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

**Important**: Replace `your_openai_api_key_here` with your actual OpenAI API key.

### 4. Running the Server

Start the development server:

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The server will be available at:
- API: http://localhost:8000
- Interactive API docs: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

## API Endpoints

### Health Check
- **GET** `/` - Basic health check
- **GET** `/health` - Detailed health information
- **GET** `/api/v1/` - API health check

### Log Analysis
- **POST** `/api/v1/analyze-log` - Analyze error log
- **GET** `/api/v1/test-ai` - Test AI service connection

### Example Request

```bash
curl -X POST "http://localhost:8000/api/v1/analyze-log" \
     -H "Content-Type: application/json" \
     -d '{
       "log": "TypeError: Cannot read property \"length\" of undefined at Object.<anonymous> (/app/src/components/UserList.js:15:23)"
     }'
```

### Example Response

```json
{
  "raw_log": "TypeError: Cannot read property \"length\" of undefined at Object.<anonymous> (/app/src/components/UserList.js:15:23)",
  "explanation": "This is a JavaScript error that occurs when you try to access the 'length' property of a variable that is undefined or null.",
  "fix": "Check if the variable is defined before accessing its properties. Add a null check: if (variable && variable.length) { ... }",
  "category": "Runtime",
  "confidence": 0.95
}
```

## Error Categories

The API categorizes errors into the following types:
- Database
- Network
- Authentication
- Configuration
- Syntax
- Runtime
- Memory
- File System
- API
- Security
- Performance
- Other

## Development

### Code Structure

- **Routers**: Handle HTTP requests and responses
- **Services**: Contain business logic (AI integration)
- **Schemas**: Define request/response models with validation
- **Config**: Manage environment variables and settings

### Testing

Test the API using the interactive docs at http://localhost:8000/docs or use tools like Postman or curl.

### Logging

The application logs important events and errors. Check the console output for debugging information.

## Future Enhancements (Phase 2+)

- Database integration for storing log analyses
- User authentication and authorization
- Log history and search functionality
- Batch log processing
- Custom error category training
- Performance metrics and analytics

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**: Ensure your API key is correctly set in the `.env` file
2. **Import Errors**: Make sure all dependencies are installed and the virtual environment is activated
3. **CORS Issues**: Check that your frontend URL is included in `ALLOWED_ORIGINS`
4. **Port Already in Use**: Change the port in the `.env` file or stop other services using port 8000

### Getting Help

Check the logs for detailed error messages. The application provides comprehensive logging for debugging purposes.
