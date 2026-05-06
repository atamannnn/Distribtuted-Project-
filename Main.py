from workers.gpu_worker import GPUWorker
from lb.LoadBalancer import RoundRobinBalancer
from master.scheduler import Scheduler
from client.LoadGenerator import run_load_test

from rag.vector_store import vector_store


def preload_documents():
    """
    Preload sample documents into vector store for RAG testing.
    """
    sample_docs = [
        "Round Robin distributes requests equally among workers.",
        "Least Connections sends requests to the least busy worker.",
        "Load Aware Routing considers worker load before assignment.",
        "RAG retrieves relevant context before LLM inference.",
        "GPU workers process AI inference tasks in parallel."
    ]

    for doc in sample_docs:
        vector_store.add_document(doc)


def main():
    print("Initializing Vector Store...")
    preload_documents()

    print("Creating GPU Workers...")
    workers = [GPUWorker(i) for i in range(4)]

    print("Initializing Load Balancer...")
    lb = RoundRobinBalancer(workers)

    print("Starting Scheduler...")
    scheduler = Scheduler(lb)

    print("Running Load Test...")
    run_load_test(scheduler, num_users=1000)


if __name__ == "__main__":
    main()