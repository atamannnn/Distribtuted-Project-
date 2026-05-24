import time
import requests
import threading
from common.models import Response, Request


class ContainerWorker:
    """
    Represents a worker running in a Docker container.
    Communicates via HTTP to the containerized worker service.
    """
    
    def __init__(self, worker_id: int, url: str):
        self.id = worker_id
        self.url = url.rstrip('/')
        self.is_alive = True
        self.active_tasks = 0
        self.last_heartbeat = time.time()
        
        # Start continuous heartbeat monitoring thread
        heartbeat_thread = threading.Thread(
            target=self.start_heartbeat,
            daemon=True
        )
        heartbeat_thread.start()
    
    def start_heartbeat(self):
        """
        Continuously monitor container health via HTTP health endpoint.
        """
        while True:
            self.update_heartbeat()
            time.sleep(2)
    
    def check_health(self) -> bool:
        """
        Check if the container worker is alive by calling /health endpoint.
        """
        try:
            response = requests.get(f"{self.url}/health", timeout=2.0)
            return response.status_code == 200
        except Exception as e:
            return False
    
    def update_heartbeat(self):
        """
        Update heartbeat timestamp if container is healthy.
        """
        if self.check_health():
            self.last_heartbeat = time.time()
            if not self.is_alive:
                self.is_alive = True
                print(f"[ContainerWorker {self.id}] Recovered at {self.url}.")
        else:
            if self.is_alive:
                self.is_alive = False
                print(f"[ContainerWorker {self.id}] Marked as DEAD at {self.url}.")
    
    def process(self, request: Request) -> Response:
        """
        Process a request by sending it to the container worker via HTTP POST.
        """
        if not self.is_alive:
            raise RuntimeError(f"Container Worker {self.id} at {self.url} is down.")
        
        self.active_tasks += 1
        start = time.time()
        
        try:
            print(f"[ContainerWorker {self.id}] Processing Request #{request.id} via {self.url}")
            
            response = requests.post(
                f"{self.url}/process",
                json={"id": request.id, "query": request.query},
                timeout=30.0
            )
            
            if response.status_code == 200:
                data = response.json()
                latency = time.time() - start
                return Response(
                    id=data["id"],
                    result=data["result"],
                    latency=latency,
                    worker_id=self.id,
                    success=data.get("success", True)
                )
            else:
                raise Exception(f"HTTP {response.status_code}: {response.text}")
        
        except Exception as e:
            latency = time.time() - start
            return Response(
                id=request.id,
                result="",
                latency=latency,
                worker_id=self.id,
                success=False,
                error=str(e)
            )
        finally:
            self.active_tasks -= 1
