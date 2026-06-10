import json
import requests
import sys
import threading

COORDINATOR_URL = "http://localhost:8000/ask"

BANNER = r"""
============================================================
      █████╗ ██╗   ██╗██████╗ ██╗████████╗     █████╗ ██╗
     ██╔══██╗██║   ██║██╔══██╗██║╚══██╔══╝    ██╔══██╗██║
     ███████║██║   ██║██║  ██║██║   ██║       ███████║██║
     ██╔══██║██║   ██║██║  ██║██║   ██║       ██╔══██║██║
     ██║  ██║╚██████╔╝██████╔╝██║   ██║       ██║  ██║██║
     ╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═╝   ╚═╝       ╚═╝  ╚═╝╚═╝

        Audit-AI | Intelligent Audit Reporting     
============================================================  
"""

DIVIDER = "=" * 64

PRESET_QUESTIONS = {
    "1": "How many completed audits are there?",
    "2": "What is the audit completion rate?",
    "3": "Generate a chart of audits by department",
    "4": "Create an executive summary of audit performance",
}

ANSI_CYAN = "\033[96m"
ANSI_GREEN = "\033[92m"
ANSI_YELLOW = "\033[93m"
ANSI_RED = "\033[91m"
ANSI_RESET = "\033[0m"


def supports_color() -> bool:
    return sys.stdout.isatty()


def color(text: str, code: str) -> str:
    if supports_color():
        return f"{code}{text}{ANSI_RESET}"
    return text


def print_banner() -> None:
    print(color(DIVIDER, ANSI_CYAN))
    print(color(BANNER, ANSI_GREEN))
    print(color("A smart audit companion for SQL, KPIs, and final reports.", ANSI_YELLOW))
    print(color(DIVIDER, ANSI_CYAN))
    print(color("Choose a preset audit query or enter your own question.", ANSI_YELLOW))
    print(color("Type 'quit', 'exit', or 'q' to stop.", ANSI_YELLOW))
    print()


def print_menu() -> None:
    print(color("Preset Audit Questions:", ANSI_YELLOW))
    for number, question in PRESET_QUESTIONS.items():
        print(color(f"  {number}. {question}", ANSI_GREEN))
    print(color("  5. Enter a custom question", ANSI_GREEN))
    print()


def display_response(response: requests.Response) -> None:
    print()
    if response.status_code != 200:
        error_text = f"Request failed with status {response.status_code}."
        print(color(error_text, ANSI_RED))
        try:
            print(response.text)
        except Exception:
            pass
        return

    try:
        payload = response.json()
        pretty = json.dumps(payload, indent=2)
        print(color(pretty, ANSI_GREEN))
    except ValueError:
        print(color(response.text, ANSI_GREEN))
    print()


def spinner(stop_event: "threading.Event") -> None:
    symbols = ["|", "/", "-", "\\"]
    idx = 0
    while not stop_event.is_set():
        sys.stdout.write(color(f"\rLoading {symbols[idx]} ", ANSI_YELLOW))
        sys.stdout.flush()
        idx = (idx + 1) % len(symbols)
        stop_event.wait(0.1)
    sys.stdout.write("\r" + " " * 20 + "\r")
    sys.stdout.flush()


def main() -> None:
    print_banner()
    while True:
        print_menu()
        choice = input(color("Select 1-4, 5 for custom, or 'q' to quit > ", ANSI_CYAN)).strip()
        if not choice:
            continue
        if choice.lower() in {"quit", "exit", "q"}:
            print(color("Goodbye. Stay audit ready.", ANSI_YELLOW))
            break

        if choice in PRESET_QUESTIONS:
            question = PRESET_QUESTIONS[choice]
        elif choice == "5":
            question = input(color("Enter your custom Audit-AI question > ", ANSI_CYAN)).strip()
            if not question:
                print(color("No question entered. Please try again.", ANSI_RED))
                continue
        else:
            question = choice

        stop_event = threading.Event()
        spinner_thread = threading.Thread(target=spinner, args=(stop_event,), daemon=True)
        spinner_thread.start()
        try:
            response = requests.post(
                COORDINATOR_URL,
                json={"question": question},
                timeout=20,
            )
            stop_event.set()
            spinner_thread.join()
            display_response(response)
        except requests.exceptions.RequestException as exc:
            stop_event.set()
            spinner_thread.join()
            print()
            print(color("Could not reach the Audit-AI coordinator.", ANSI_RED))
            print(color(str(exc), ANSI_RED))
            print()


if __name__ == "__main__":
    main()
