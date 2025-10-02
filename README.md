# Koios - RAG Backend (FastAPI + Pinecone + MongoDB + Ollama)

A minimal, clean, and fast-to-ship backend that satisfies the core of the assignment: 
- REST API for chat sessions and messages
- RAG using Pinecone (embeddings via `sentence-transformers`)
- Chat history persisted to MongoDB
- Pluggable LLM (Ollama by default)

## Features

- **RESTful API**: A comprehensive set of endpoints for managing chat sessions and messages.
- **RAG Implementation**: Integration with Pinecone for Retrieval-Augmented Generation.
- **MongoDB Integration**: Chat history is persisted to a MongoDB database.
- **Pluggable LLM**: The default LLM is Ollama, but it can be easily swapped with other providers like AWS Bedrock.
- **Clean Architecture**: The project follows the Clean Architecture principles, ensuring a separation of concerns and maintainability.
- **SOLID Principles**: The codebase adheres to the SOLID principles of object-oriented design.
- **Dockerized Environment**: The entire application can be run using Docker Compose, simplifying the setup and deployment process.

## Architecture

The project is structured following the Clean Architecture principles, which ensures a clear separation of concerns and makes the codebase more maintainable and scalable. The architecture is divided into three main layers:

- **Domain**: This layer contains the core business logic and entities of the application. It is independent of any external frameworks or libraries.
- **Application**: This layer orchestrates the use cases of the application. It depends on the Domain layer but is independent of the presentation and infrastructure layers.
- **Adapters**: This layer acts as a bridge between the application and the external services. It contains controllers that handle incoming requests and repositories that abstract the data access from the application layer.
- **Externals/Infrastructure**: This layer contains the implementation details for external services and frameworks. This includes the FastAPI application setup, database connections, dependency injection containers, and API routers.

This architecture allows for a high degree of flexibility and testability, as the core business logic is decoupled from the implementation details.

## Technologies

- **Python 3.12**
- **FastAPI**: A modern, fast (high-performance), web framework for building APIs with Python 3.7+ based on standard Python type hints.
- **MongoDB**: A NoSQL database used for storing chat history.
- **Pinecone**: A vector database for similarity search in the RAG implementation.
- **Ollama**: A local LLM provider.
- **Sentence-Transformers**: A Python framework for state-of-the-art sentence, text, and image embeddings.
- **Docker**: A platform for developing, shipping, and running applications in containers.
- **Poetry**: A tool for dependency management and packaging in Python.
- **Uvicorn**: An ASGI server for running FastAPI applications.
- **Pydantic**: Used for data validation and settings management.
- **python-decouple & python-dotenv**: For managing environment variables.
- **witch-doctor**: A dependency injection container.
- **loglifos**: For application logging.
- **pyfiglet**: For generating ASCII art text.

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### 1. Environment Variables

Copy the `.env.example` file to `.env` and fill in the required values:

```bash
cp .env.example .env
```

### 2. Running the Application

To run the application, simply use Docker Compose:

```bash
docker-compose up --build
```

This command will build the Docker images and start the backend, MongoDB, and Ollama services.

### 3. Pulling the Ollama Model

After the services are up and running, you need to pull the Ollama model. You can do this by executing the following command in a separate terminal:

```bash
docker exec -it ollama ollama pull llama3.1:8b-instruct
```

### 4. Create a Session and Chat

Now you can create a chat session and start sending messages.

First, create a new chat session. The response will contain a `session_id` and a `user_id`.
```bash
# Create a new chat session
curl -s -X POST http://localhost:8000/api/chat/sessions | jq
```

Next, use the `session_id` and `user_id` to send a message.
```bash
# Send a message (replace {SESSION_ID} and {USER_ID})
curl -s -X POST http://localhost:8000/api/chat/sessions/{SESSION_ID}/messages/{USER_ID} \
-H "Content-Type: application/json" \
-d '{"message": "How do I verify my account?"}' | jq
```

## API Endpoints

- `POST /api/chat/sessions`: Creates a new chat session.
- `GET /api/chat/sessions/{session_id}/messages/{user_id}`: Retrieves the messages for a given session and user.
- `POST /api/chat/sessions/{session_id}/messages/{user_id}`: Sends a message to a chat session.

## Project Structure

```
src/
├── adapters/         # Connects application to external services
│   ├── controllers/
│   ├── extensions/
│   ├── ports/
│   └── repositories/
├── application/      # Application use cases and business logic
│   ├── data_types/
│   ├── exceptions/
│   ├── ports/
│   └── use_cases/
├── domain/           # Core domain entities and business rules
│   ├── entities/
│   ├── exceptions/
│   └── models/
└── externals/        # Frameworks, drivers, and external tools
    ├── infrastructure/
    ├── ports/
    ├── routers/
    └── service/
```

- **`src/domain`**: Contains the core domain entities and business rules. It is the innermost layer and has no dependencies on other layers.
- **`src/application`**: Contains the application's use cases (business logic). It orchestrates the flow of data between the domain and the infrastructure layers.
- **`src/adapters`**: Contains the adapters that act as a bridge between the application and external services. This includes controllers and repository implementations.
- **`src/externals`**: Contains the implementation details for external services and frameworks, such as the FastAPI setup, database clients, and API routers.
