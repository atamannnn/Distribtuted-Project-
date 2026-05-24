import time
import threading

from common.models import Response
from llm.inference import run_llm
from rag.retriever import retrieve_context


class GPUWorker:

    def __init__(self, worker_id: int):

        self.id = worker_id
        self.is_alive = True
        self.active_tasks = 0

        # Heartbeat timestamp
        self.last_heartbeat = time.time()

        # Start continuous heartbeat thread
        heartbeat_thread = threading.Thread(
            target=self.start_heartbeat,
            daemon=True
        )

        heartbeat_thread.start()

    def start_heartbeat(self):
        """
        Continuously send heartbeat signals
        while worker is alive.
        """

        while self.is_alive:

            self.last_heartbeat = time.time()

            time.sleep(2)

    def process(self, request):
        """
        Process a single inference request.

        Includes:
        - RAG retrieval
        - LLM inference
        - Latency tracking
        """

        if not self.is_alive:
            raise RuntimeError(f"Worker {self.id} is down.")

        self.active_tasks += 1

        start = time.time()

        try:

            print(f"[Worker {self.id}] Processing Request #{request.id}")

            # RAG Retrieval
            context = retrieve_context(request.query)

            # LLM Inference
            result = run_llm(request.query, context)

            latency = time.time() - start

            return Response(
                id=request.id,
                result=result,
                latency=latency,
                worker_id=self.id,
                success=True
            )

        except Exception as e:

            return Response(
                id=request.id,
                result="",
                latency=0.0,
                worker_id=self.id,
                success=False,
                error=str(e)
            )

        finally:

            self.active_tasks -= 1