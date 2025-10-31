import time
import schedule
from break_agent import MindfulBreakAgent

def start_scheduler(agent: MindfulBreakAgent, message: str):
    print(message)
    result = agent.record_break(message)
    return result

def run_background():
    agent = MindfulBreakAgent()
    schedule.every(2).hours.do(lambda: start_scheduler(agent, agent.advise_user()))
    while True:
        schedule.run_pending()
        time.sleep(60)
