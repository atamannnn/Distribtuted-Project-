
from common.models import Request, Response


class Scheduler:
    def __init__(self, load_balancer):
        self.lb = load_balancer

    def handle_request(self, request: Request) -> Response:
        """
        Receive incoming request and dispatch it via load balancer.
        """
        print(f"[Scheduler] Dispatching Request #{request.id}")

        try:
            response = self.lb.dispatch(request)

            print(
                f"[Scheduler] Completed Request #{request.id} "
                f"via Worker {response.worker_id}"
            )

            return response

        except Exception as e:
            print(f"[Scheduler] Failed Request #{request.id}: {str(e)}")

            return Response(
                id=request.id,
                result="",
                latency=0.0,
                success=False,
                error=str(e)
            )