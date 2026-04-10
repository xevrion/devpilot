import sys

# sys.argv[0] = "main.py"
# sys.argv[1] = the goal user typed
from config import Config
from agent import run_agent

Config.validate()

if len(sys.argv) < 2:
    print('Usage: python main.py "your goal here"')
    sys.exit(1)

run_agent(sys.argv[1])
