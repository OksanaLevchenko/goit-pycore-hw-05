import sys

def parse_log_line(line: str) -> dict:
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        return {}
    return {"date": parts[0], "time": parts[1], "level": parts[2], "message": parts[3]}

def load_logs(file_path: str) -> list:
    logs = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            item = parse_log_line(line)
            if item:
                logs.append(item)
    return logs

def filter_logs_by_level(logs: list, level: str) -> list:
    level = level.upper()
    return [log for log in logs if log["level"] == level]

def count_logs_by_level(logs: list) -> dict:
    counts = {}
    for log in logs:
        lvl = log["level"]
        counts[lvl] = counts.get(lvl, 0) + 1
    return counts

def display_log_counts(counts: dict):
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for lvl in ["INFO", "DEBUG", "ERROR", "WARNING"]:
        print(f"{lvl:<16} | {counts.get(lvl, 0)}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py path/to/logfile.log [level]")
        return

    file_path = sys.argv[1]
    logs = load_logs(file_path)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if len(sys.argv) >= 3:
        level = sys.argv[2].upper()
        items = filter_logs_by_level(logs, level)
        print(f"\nДеталі логів для рівня '{level}':")
        for log in items:
            print(f"{log['date']} {log['time']} - {log['message']}")

if __name__ == "__main__":
    main()