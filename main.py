# P4 — Silent Execution
# Harmless simulation: all data is fictional and kept in memory.
# No real browser data or files are accessed or changed.

from datetime import datetime
import math


EXPECTED_CATEGORIES = (
    "bookmarks",
    "history",
    "cookies",
    "saved_logins",
)

PROFILE_DATA = {
    "bookmarks": ["demo_bookmark_01", "demo_bookmark_02"],
    "history": ["demo_visit_01", "demo_visit_02", "demo_visit_03"],
    "cookies": ["demo_cookie_01", "demo_cookie_02"],
    "saved_logins": ["demo_login_01"],
}

# Each name is just a dictionary key, not a real file.
FAKE_FILE_REGISTRY = {
    "archive_opale_613.txt": {
        "category": "bookmarks",
        "status": "available",
    },
    "fake_history_entry_01": {
        "category": "history",
        "status": "available",
    },
    "fake_cookie_entry_01": {
        "category": "cookies",
        "status": "available",
    },
    "fake_login_entry_01": {
        "category": "saved_logins",
        "status": "available",
    },
}

EVENT_LOG = []


def log_event(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {message}"
    EVENT_LOG.append(entry)
    print(entry)


def show_profile_counts():
    print("\nFictional browser-profile categories:")
    for category in EXPECTED_CATEGORIES:
        if category not in PROFILE_DATA:
            print(f"  {category}: MISSING")
        elif not isinstance(PROFILE_DATA[category], list):
            print(f"  {category}: INVALID DATA")
        else:
            print(f"  {category}: {len(PROFILE_DATA[category])} item(s)")


def get_registry_counts():
    counts = {"available": 0, "blocked": 0, "other": 0}

    for details in FAKE_FILE_REGISTRY.values():
        status = details.get("status", "unknown")
        if status in counts:
            counts[status] += 1
        else:
            counts["other"] += 1

    return counts


def show_snapshot(title):
    print(f"\n--- {title} ---")
    show_profile_counts()

    counts = get_registry_counts()
    print("\nFake registry status counts:")
    print(f"  available: {counts['available']}")
    print(f"  blocked:   {counts['blocked']}")
    print(f"  other:     {counts['other']}")

    print("\nFake registry entries:")
    for name, details in FAKE_FILE_REGISTRY.items():
        print(f"  {name} [{details['category']}]: {details['status']}")


def block_fake_file(name):
    details = FAKE_FILE_REGISTRY.get(name)

    if details is None:
        log_event(f"Skipped unknown fake entry: {name}")
        return

    status = details.get("status")

    if status == "blocked":
        log_event(f"Repeated attempt ignored: {name} is already blocked.")
    elif status != "available":
        log_event(f"Skipped {name}: unexpected status '{status}'.")
    else:
        details["status"] = "blocked"
        log_event(f"Simulated status change: {name} available -> blocked.")


def run_simulated_incident():
    print("\n=== Harmless in-memory incident simulation ===")
    show_snapshot("BEFORE incident")

    log_event("Simulated ransomware incident started; records are in memory only.")

    for name in list(FAKE_FILE_REGISTRY):
        block_fake_file(name)

    log_event("Simulation finished; no real files were accessed or changed.")
    show_snapshot("AFTER incident")


def restore_fake_file(name):
    details = FAKE_FILE_REGISTRY.get(name)

    if details is None:
        log_event(f"Skipped unknown fake entry: {name}")
        return

    status = details.get("status")

    if status == "available":
        log_event(f"Repeated restore ignored: {name} is already available.")
    elif status != "blocked":
        log_event(f"Skipped restoring {name}: unexpected status '{status}'.")
    else:
        details["status"] = "available"
        log_event(f"Simulated restoration: {name} blocked -> available.")


def restore_fake_files():
    print("\n=== Restore simulated entries ===")
    show_snapshot("BEFORE restoration")

    log_event("Simulated restoration started.")

    for name in list(FAKE_FILE_REGISTRY):
        restore_fake_file(name)

    log_event("Simulated restoration finished.")
    show_snapshot("AFTER restoration")


def show_event_log():
    print("\n--- Timestamped event log ---")
    if not EVENT_LOG:
        print("  No events logged yet.")
    else:
        for entry in EVENT_LOG:
            print(f"  {entry}")


def calculate(number1, operation, number2):
    if operation == "+":
        return number1 + number2
    if operation == "-":
        return number1 - number2
    if operation == "*":
        return number1 * number2
    if operation == "/":
        return number1 / number2
    if operation == "%":
        return number1 % number2
    if operation == "**":
        if number1 < 0 and not number2.is_integer():
            raise ValueError("A negative base needs a whole-number exponent.")
        return number1 ** number2

    raise ValueError("Unsupported operation.")


def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")


def run_calculator():
    print("\n--- Calculator ---")

    while True:
        try:
            number1 = float(input("First number: "))
            operation = input("Operation (+, -, *, /, %, **): ").strip()

            if operation not in ("+", "-", "*", "/", "%", "**"):
                print("Unsupported operation. Try again.\n")
                continue

            number2 = float(input("Second number: "))

            if not math.isfinite(number1) or not math.isfinite(number2):
                print("Please enter finite numbers.\n")
                continue

        except ValueError:
            print("Please enter valid numbers.\n")
            continue

        try:
            result = calculate(number1, operation, number2)

            if not math.isfinite(result):
                raise OverflowError("The result is too large.")

        except ZeroDivisionError:
            print("Cannot divide or take a remainder by zero.\n")
            continue
        except (ValueError, OverflowError) as error:
            print(f"Cannot calculate: {error}\n")
            continue

        print(f"Result: {number1} {operation} {number2} = {result}")
        log_event(f"Calculator result: {number1} {operation} {number2} = {result}")

        if ask_yes_no("Trigger the safe in-memory simulation? (y/n): "):
            run_simulated_incident()

        if not ask_yes_no("Calculate another expression? (y/n): "):
            return


def main():
    print("P4 — Silent Execution (simulation only)")
    log_event("Program started; all sample data is fictional and in memory.")
    show_snapshot("INITIAL STATE")

    while True:
        print("\nMenu:")
        print("  1. Calculator")
        print("  2. Restore simulated entries")
        print("  3. Show current status")
        print("  4. Show event log")
        print("  0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            run_calculator()
        elif choice == "2":
            restore_fake_files()
        elif choice == "3":
            show_snapshot("CURRENT STATE")
        elif choice == "4":
            show_event_log()
        elif choice == "0":
            log_event("Program exited.")
            show_event_log()
            print("Goodbye.")
            break
        else:
            print("Please choose one of the listed options.")


if __name__ == "__main__":
    main()