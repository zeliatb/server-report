import csv
import json


def load_servers(filename):
    """Step 1: Load servers.json and handle a missing file."""
    try:
        with open(filename, "r") as file:
            servers = json.load(file)
            return servers
    except FileNotFoundError:
        print(f"Error: {filename} was not found.")
        return None


def count_servers(servers):
    """Step 2: Count running and stopped servers."""
    running = 0
    stopped = 0

    for server in servers:
        if server["status"] == "running":
            running = running + 1
        elif server["status"] == "stopped":
            stopped = stopped + 1

    return running, stopped


def find_missing_owner(servers):
    """Step 3: List servers with no owner tag."""
    missing = []

    for server in servers:
        tags = server["tags"]
        if "owner" not in tags:
            missing.append(server["name"])

    return missing


def flag_high_cpu(servers):
    """Step 4: Flag servers using 80% CPU or more."""
    high_cpu_servers = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu_servers.append(server)

    return high_cpu_servers


def save_report(flagged_servers, filename):
    """Step 5: Save the flagged servers to report.csv."""
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "env", "status", "cpu"])

        for server in flagged_servers:
            writer.writerow([
                server["name"],
                server["env"],
                server["status"],
                server["cpu"]
            ])


# Run the 5 steps in order
servers = load_servers("servers.json")

if servers is not None:
    running_count, stopped_count = count_servers(servers)
    missing_owner_list = find_missing_owner(servers)
    flagged_list = flag_high_cpu(servers)

    # Build a list of just the high-CPU server names for printing
    flagged_names = []
    for server in flagged_list:
        flagged_names.append(server["name"])

    print(f"Servers: {len(servers)}")
    print(f"Running: {running_count}")
    print(f"Stopped: {stopped_count}")
    print(f"Missing owner tag: {', '.join(missing_owner_list)}")
    print(f"High CPU (80%+): {', '.join(flagged_names)}")

    save_report(flagged_list, "report.csv")
    print("Report saved to report.csv")