import threading
import time


class HeartBeatMonitor:
    """
    Monitor GPU workers and detect failures.
    """

    def __init__(self, workers, timeout: float = 5.0, check_interval: float = 2.0):
        self.workers = workers
        self.timeout = timeout
        self.check_interval = check_interval
        self.running = False

    def check_workers(self):
        """
        Continuously check worker heartbeats.
        """

        while self.running:

            current_time = time.time()

            for worker in self.workers:

                elapsed = current_time - worker.last_heartbeat

                if elapsed > self.timeout:

                    if worker.is_alive:
                        worker.is_alive = False

                        print(
                            f"[HeartbeatMonitor] "
                            f"Worker {worker.id} marked as DEAD."
                        )

                else:

                    if not worker.is_alive:
                        worker.is_alive = True

                        print(
                            f"[HeartbeatMonitor] "
                            f"Worker {worker.id} recovered."
                        )

            time.sleep(self.check_interval)

    def start(self):
        """
        Start heartbeat monitoring thread.
        """

        self.running = True

        monitor_thread = threading.Thread(
            target=self.check_workers,
            daemon=True
        )

        monitor_thread.start()

        print("[HeartbeatMonitor] Started monitoring workers.")

    def stop(self):
        """
        Stop heartbeat monitor.
        """

        self.running = False

        print("[HeartbeatMonitor] Monitoring stopped.")