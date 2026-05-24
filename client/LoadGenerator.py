import threading
from common.models import Request

AUTO_QUERIES = [
    "What is load balancing?",
    "Explain distributed systems",
    "What is RAG?",
    "Define GPU cluster",
    "What is fault tolerance?"
]

def simulate_user(scheduler, user_id):
    query = AUTO_QUERIES[user_id % len(AUTO_QUERIES)]

    request = Request(
        id=user_id,
        query=query
    )

    response = scheduler.handle_request(request)

    print(
        f"\n[Client] Response #{response.id}"
        f"\nWorker: {response.worker_id}"
        f"\nLatency: {response.latency:.3f}s"
        f"\nSuccess: {response.success}"
        f"\nAnswer: {response.result}\n"
    )

def run_load_test(scheduler, num_users=1000):
    threads = []

    for i in range(num_users):
        t = threading.Thread(target=simulate_user, args=(scheduler, i))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()