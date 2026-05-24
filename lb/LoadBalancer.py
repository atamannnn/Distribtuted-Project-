from typing import List

from requests import request

from workers import worker


class RoundRobinBalancer:
    def __init__(self, workers: List):
        if not workers:
            raise ValueError("Worker list cannot be empty.")

        self.workers = workers
        self.index = 0

    def get_next_worker(self):
        """
        Select next available worker using Round Robin strategy.
        Skips failed/inactive workers.
        """
        checked = 0

        while checked < len(self.workers):
            worker = self.workers[self.index]
            self.index = (self.index + 1) % len(self.workers)

            if worker.is_alive:
                return worker

            checked += 1

        raise RuntimeError("No active workers available.")

    def dispatch(self, request):
        """
        Dispatch request to selected worker.
        """
        worker = self.get_next_worker()
        print(
        f"[LoadBalancer] Routing Request "
        f"#{request.id} to Worker {worker.id}"
    )
        return worker.process(request)
    
    
   