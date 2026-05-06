import threading


from common.models import Request


def simulate_user(scheduler, user_id: int):
    """
    Simulate a single user sending one request.
    """
    request = Request(
        id=user_id,
        query=f"Query from User {user_id}"
    )

    response = scheduler.handle_request(request)

    print(
        f"[Client] Response #{response.id} | "
        f"Worker: {response.worker_id} | "
        f"Latency: {response.latency:.3f}s | "
        f"Success: {response.success}"
    )


def run_load_test(scheduler, num_users: int = 1000):
    """
    Simulate concurrent users using threads.
    """
    threads = []

    for i in range(num_users):
        t = threading.Thread(
            target=simulate_user,
            args=(scheduler, i)
        )

        threads.append(t)
        t.start()

    for t in threads:
        t.join()