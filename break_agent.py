from datetime import datetime, timedelta
from pathlib import Path
import json
from utils.messages import get_random_break_message

class MindfulBreakAgent:
    def __init__(self):
        self.break_interval = timedelta(hours=2)
        self.log_path = Path("data/break_log.json")
        self.ensure_log_exists()

    def ensure_log_exists(self):
        if not self.log_path.exists():
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.log_path, "w") as f:
                json.dump([], f, indent=4)

    def get_next_break_time(self):
        return datetime.now() + self.break_interval

    def record_break(self, message):
        scheduled_time = self.get_next_break_time().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_path, "r") as f:
            logs = json.load(f)
        logs.append({"scheduled_time": scheduled_time, "message": message})
        with open(self.log_path, "w") as f:
            json.dump(logs, f, indent=4)
        return f"✅ Break scheduled at {scheduled_time}"

    def advise_user(self):
        return get_random_break_message()
