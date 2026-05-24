from workers.container_worker import ContainerWorker
from lb.LoadBalancer import RoundRobinBalancer
from master.scheduler import Scheduler
from master.HeartBeatMonitor import HeartBeatMonitor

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

    print("Creating Container Workers...")
    worker_urls = [
        "http://localhost:8001",
        "http://localhost:8002",
        "http://localhost:8003",
        "http://localhost:8004"
    ]
    workers = [ContainerWorker(i, url) for i, url in enumerate(worker_urls)]
    

    print("Starting Heartbeat Monitor...")
    heartbeat_monitor = HeartBeatMonitor(workers)
    heartbeat_monitor.start()

    print("Initializing Load Balancer...")
    lb = RoundRobinBalancer(workers)

    print("Starting Scheduler...")
    scheduler = Scheduler(lb)

    print("Running Load Test...")
    run_load_test(scheduler, num_users=10)

    print("Stopping Heartbeat Monitor...")
    heartbeat_monitor.stop()


if __name__ == "__main__":
    main()