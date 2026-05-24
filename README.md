# Distributed Computing Final Project

This project implements a distributed LLM inference system with load balancing, RAG (Retrieval-Augmented Generation), and heartbeat monitoring.

## Architecture

- **Master**: Routes requests to workers using load balancing strategies.
- **Workers**: Handle LLM inference with GPU support and RAG retrieval.
- **Load Balancers**: Round Robin, Least Connections, Load Aware.
- **RAG**: Vector store for document retrieval.
- **Client**: Load generator for testing.

## Prerequisites

- Python 3.11+
- Ollama installed and running (with llama3 model)
- Docker and Docker Compose (for containerized workers)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. Install Python dependencies:
   ```bash
   pip install fastapi uvicorn requests ollama
   ```

3. Ensure Ollama is running:
   ```bash
   ollama serve
   ollama pull llama3
   ```

## Running the Project

### Local Run (Recommended)

Run the entire system locally using threads:

```bash
python Main.py
```

This will:
- Initialize the vector store with sample documents
- Start 4 GPU workers
- Start heartbeat monitoring
- Initialize load balancer (Round Robin)
- Start the scheduler

### Docker Run (Workers Only)

To run workers in Docker containers:

1. Update `docker-compose.yml` if needed (currently has 4 workers on ports 8001-8004)

2. Build and run workers:
   ```bash
   docker-compose up --build
   ```

3. Run master locally:
   ```bash
   uvicorn master.app:app --host 0.0.0.0 --port 8000
   ```

   Note: Update `WORKERS` list in `master/app.py` to match container IPs/ports.

### Testing

Use the load generator to test the system:

```python
from client.LoadGenerator import run_load_test
run_load_test(num_requests=10)
```

Or run the master API:

```bash
curl -X POST "http://localhost:8000/request" \
     -H "Content-Type: application/json" \
     -d '{"id": 1, "query": "What is Round Robin?"}'
```

## Configuration

- Modify worker count in `Main.py`
- Change load balancing strategy in `Main.py` (RoundRobinBalancer, LeastConnectionsBalancer, LoadAwareBalancer)
- Update Ollama model in `llm/inference.py`
- Adjust heartbeat intervals in `master/HeartBeatMonitor.py`

## Components

- `master/`: Master node with scheduler and heartbeat monitor
- `workers/`: Worker nodes with GPU processing
- `lb/`: Load balancing algorithms
- `rag/`: Retrieval-Augmented Generation components
- `llm/`: LLM inference using Ollama
- `client/`: Load testing client
- `common/`: Shared models and utilities</content>
<parameter name="filePath">e:\Spring 26\Distributed Computing\FinalProject\README.md