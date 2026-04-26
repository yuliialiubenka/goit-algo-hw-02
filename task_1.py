"""Task 1: request processing simulation using queue.Queue."""

from dataclasses import dataclass
from queue import Queue
from random import randint
from time import sleep, strftime

MAX_QUEUE_SIZE = 20
RESUME_QUEUE_SIZE = 10
MAX_REQUESTS_TO_GENERATE = 3
MIN_REQUESTS_TO_PROCESS = 1
MAX_REQUESTS_TO_PROCESS = 2


@dataclass
class Request:
    """Single request in the service center queue."""

    request_id: int
    created_at: str
    client_name: str
    issue_type: str


def generate_request(request_queue: Queue[Request], request_id: int) -> None:
    """Create a request and add it to the queue."""

    # Sample data for randomized request generation.
    names = ["Olena", "Andrii", "Maksym", "Iryna", "Dmytro", "Sofiia"]
    issues = [
        "Password reset",
        "Payment issue",
        "Profile update",
        "Delivery question",
        "Account recovery",
    ]

    new_request = Request(
        request_id=request_id,
        created_at=strftime("%H:%M:%S"),
        client_name=names[randint(0, len(names) - 1)],
        issue_type=issues[randint(0, len(issues) - 1)],
    )
    request_queue.put(new_request)

    print(
        f"[+ ] New request #{new_request.request_id}: "
        f"{new_request.client_name} | {new_request.issue_type}"
        f" | Сreated at {new_request.created_at}"
    )


def process_request(request_queue: Queue[Request]) -> None:
    """Process one request from the queue if available."""

    if request_queue.empty():
        # Show that there is nothing left to process in this cycle.
        print("[i ] Queue is empty, nothing to process.")
        return

    request = request_queue.get()

    print(
        f"[ok] Processing request #{request.request_id}: "
        f"{request.client_name} | {request.issue_type} "
        f"| Сreated at {request.created_at}"
    )


def process_requests(request_queue: Queue[Request], max_requests: int) -> None:
    """Process several requests from the queue in one cycle."""

    requests_processed = 0

    # Keep processing until we hit the cycle limit or the queue becomes empty.
    while requests_processed < max_requests and not request_queue.empty():
        process_request(request_queue)

        requests_processed += 1


def run_service_center(delay_seconds: float = 0.7) -> None:
    """Run a simulation loop until user stops it."""

    request_queue: Queue[Request] = Queue()
    next_request_id = 1
    cycle = 1
    accepting_new_requests = True

    print("Service center simulation started.")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            print(f"--- Cycle {cycle} ---")

            queue_size = request_queue.qsize()

            # Pause intake when the queue becomes too large.
            if queue_size >= MAX_QUEUE_SIZE:
                accepting_new_requests = False

            # Resume intake once the queue has been reduced enough.
            if not accepting_new_requests and queue_size <= RESUME_QUEUE_SIZE:
                accepting_new_requests = True

            if not accepting_new_requests:
                # Inform the user that new requests are temporarily blocked.
                print(
                    f"[i ] Queue limit reached ({MAX_QUEUE_SIZE}). "
                    "New requests are temporarily paused."
                )

                new_requests_count = 0
            else:
                # Generate a random number of requests, but stay within the limit.
                available_slots = MAX_QUEUE_SIZE - queue_size
                new_requests_count = min(
                    randint(0, MAX_REQUESTS_TO_GENERATE), available_slots
                )

            if new_requests_count == 0:
                print("[i ] No new requests this cycle.")

            for _ in range(new_requests_count):
                generate_request(request_queue, next_request_id)

                next_request_id += 1

            # Randomize processing speed so the queue sometimes grows and sometimes shrinks.
            requests_to_process = randint(
                MIN_REQUESTS_TO_PROCESS, MAX_REQUESTS_TO_PROCESS
            )

            process_requests(request_queue, requests_to_process)
            print(f"[i ] Requests left in queue: {request_queue.qsize()}\n")

            cycle += 1
            sleep(delay_seconds)
    except KeyboardInterrupt:
        print("\nSimulation stopped by user.")

    print("Simulation finished.")


if __name__ == "__main__":
    run_service_center()
