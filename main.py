from datetime import datetime
import database as db

TIME_FMT = "%Y-%m-%d %H:%M"
DATE_FMT = "%Y-%m-%d"


# ---------- input helpers ----------
def ask_text(prompt, current=None):
    while True:
        hint = f" [{current}]" if current is not None else ""
        value = input(f"{prompt}{hint}: ").strip()
        if not value and current is not None:
            return current
        if value:
            return value
        print("  This field cannot be empty.")


def ask_int(prompt, current=None, minimum=1):
    while True:
        hint = f" [{current}]" if current is not None else ""
        value = input(f"{prompt}{hint}: ").strip()
        if not value and current is not None:
            return current
        try:
            number = int(value)
            if number >= minimum:
                return number
            print(f"  Enter a number >= {minimum}.")
        except ValueError:
            print("  Please enter a whole number.")


def ask_float(prompt, current=None):
    while True:
        hint = f" [{current}]" if current is not None else ""
        value = input(f"{prompt}{hint}: ").strip()
        if not value and current is not None:
            return current
        try:
            number = float(value)
            if number >= 0:
                return number
            print("  Fee cannot be negative.")
        except ValueError:
            print("  Please enter a valid amount.")


def ask_datetime(prompt, fmt, example, current=None):
    while True:
        hint = f" [{current}]" if current is not None else ""
        value = input(f"{prompt} (e.g. {example}){hint}: ").strip()
        if not value and current is not None:
            return current
        try:
            datetime.strptime(value, fmt)
            return value
        except ValueError:
            print(f"  Invalid format. Use: {example}")


def ask_event_id():
    try:
        return int(input("Enter Event ID: ").strip())
    except ValueError:
        print("  Event ID must be a number.")
        return None


# ---------- display ----------
def print_events(events):
    if not events:
        print("\nNo events found.")
        return
    line = "-" * 110
    print("\n" + line)
    print(f"{'ID':<5}{'Name':<22}{'Venue':<18}{'Time':<18}"
          f"{'Team':<6}{'Fee':<9}{'Cap.':<7}{'Deadline':<12}")
    print(line)
    for e in events:
        print(f"{e[0]:<5}{e[1][:20]:<22}{e[2][:16]:<18}{e[3]:<18}"
              f"{e[4]:<6}{e[5]:<9.2f}{e[6]:<7}{e[7]:<12}")
    print(line)


# ---------- actions ----------
def add_event():
    print("\n--- Add New Event ---")
    name = ask_text("Event name")
    venue = ask_text("Venue")
    event_time = ask_datetime("Event date & time", TIME_FMT, "2026-12-20 10:30")
    team_size = ask_int("Team size")
    fee = ask_float("Registration fee")
    capacity = ask_int("Venue capacity")
    deadline = ask_datetime("Registration deadline", DATE_FMT, "2026-12-15")

    if datetime.strptime(deadline, DATE_FMT) > datetime.strptime(event_time, TIME_FMT):
        print("  Warning: the deadline is after the event time.")

    event_id = db.add_event(name, venue, event_time, team_size, fee, capacity, deadline)
    print(f"\nEvent added successfully with ID {event_id}.")


def view_all():
    print("\n--- All Events ---")
    print_events(db.get_all_events())


def update_event():
    print("\n--- Update Event ---")
    event_id = ask_event_id()
    if event_id is None:
        return
    event = db.get_event(event_id)
    if not event:
        print("  No event with that ID.")
        return

    print_events([event])
    print("Press Enter to keep the current value.\n")

    name = ask_text("Event name", event[1])
    venue = ask_text("Venue", event[2])
    event_time = ask_datetime("Event date & time", TIME_FMT, "2026-12-20 10:30", event[3])
    team_size = ask_int("Team size", event[4])
    fee = ask_float("Registration fee", event[5])
    capacity = ask_int("Venue capacity", event[6])
    deadline = ask_datetime("Registration deadline", DATE_FMT, "2026-12-15", event[7])

    db.update_event(event_id, name, venue, event_time, team_size, fee, capacity, deadline)
    print("\nEvent updated successfully.")


def delete_event():
    print("\n--- Delete Event ---")
    event_id = ask_event_id()
    if event_id is None:
        return
    event = db.get_event(event_id)
    if not event:
        print("  No event with that ID.")
        return

    print_events([event])
    answer = input("Are you sure? (yes/no): ").strip().lower()
    if answer in ("y", "yes"):
        db.delete_event(event_id)
        print("Event deleted.")
    else:
        print("Deletion cancelled.")


# ---------- menu ----------
def main():
    db.init_db()
    actions = {"1": add_event, "2": view_all, "3": update_event, "4": delete_event}

    while True:
        print("\n===== EVENT MANAGER =====")
        print("1. Add an event")
        print("2. View all events")
        print("3. Update event details")
        print("4. Delete an event")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()