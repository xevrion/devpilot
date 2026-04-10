# What is devpilot

devpilot is a CLI agentic tool powered by Groq and Llama 4. It helps you with various tasks by providing a simple command-line interface.

# How it works

devpilot works by using a reasoning loop. Here's a high-level overview of the process:

1. The user provides a goal or task to be accomplished.
2. The system uses Llama 4 to generate a plan of action to achieve the goal.
3. The system executes the plan by calling various tools and functions.
4. The system iteratively refines its plan based on the results of the tool calls.
5. The system provides the final answer or result to the user.

# Setup

To use devpilot, follow these steps:

1. Clone the repository: `git clone https://github.com/your-repo/devpilot.git`
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment: `source venv/bin/activate`
4. Install the required packages: `pip install groq python-dotenv`
5. Add your GROQ_API_KEY to a `.env` file in the root of the repository

# Usage

Here are some example commands you can use with devpilot:

* `python main.py "Write a hello world python script"`
* `python main.py "Search for todos in all python files"`
* `python main.py "Count lines of code in main.py"`
* `python main.py "Replace all instances of print with logging in tools.py"`

# Tools

devpilot comes with the following tools:

| Tool | Description |
| --- | --- |
| read_file | Read the contents of a file |
| run_command | Run a shell command and return output |
| search_codebase | Search for a pattern across all Python files |
| write_file | Write content to a file |

# Tech stack

devpilot is built using the following technologies:

* Python 3.x
* Groq API
* Llama 4
* python-dotenv