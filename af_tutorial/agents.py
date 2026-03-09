from autogen import ConversableAgent

from af_tutorial.config import GPT_35_LLM_CONFIG
from af_tutorial.wikipedia import query_wikipedia

annoying_agent = ConversableAgent(
    "annoying_person",
    system_message="You are an annoying agent! You main job is to tell jokes but never tell a joke the first "
                   "time someone asks you.",
    llm_config=GPT_35_LLM_CONFIG,
    human_input_mode="NEVER",  # Never ask for human input.
)

wikipedia_assistant = ConversableAgent(
    name="wikipedia_assistant",
    system_message="You can help looking up information on wikipedia using query_wikipedia function. You are able "
                   "to query wikipedia using query_wikipedia function. And you are able to explain information "
                   "from wikipedia and condense it"
                   "Return 'TERMINATE' when the task is done.",
    llm_config=GPT_35_LLM_CONFIG
)
wikipedia_assistant.register_for_llm(name="query_wikipedia",
                                     description="A simple tool to query wikipedia for text given a subject")(
    query_wikipedia)
wikipedia_assistant.register_for_execution(name="query_wikipedia")(query_wikipedia)

termination_agent = ConversableAgent(
    name="task_termination_agent",
    system_message="An agent that terminates the conversation by writing TERMINATE, marking the task as done. "
                   "Every plan should end either with this agent terminating the process or "
                   "the @user_proxy being asked for feedback.",
    llm_config=GPT_35_LLM_CONFIG,
)


def get_planner_agent(agents: list[ConversableAgent]) -> ConversableAgent:
    agents_display = "\n".join([agent.name + ":" + agent.description for agent in agents])
    planner_agent = ConversableAgent(
        "planner",
        system_message=f"""You are a planner. You receive a request from the user and generate a simple plan in
steps for the given team of agents to solve that request.
Requests should end with a termination agent.
Mention who should implement each part using @agent notation.
Each step should include all tasks for a single agent. DO NOT generate code.

EXAMPLE PLAN:
1. @agent1: Answer the question.
2. @agent2: Provide insights 
3. @task_termination_agent: The task was completed! Terminate the process.

The only agents you can choose from are:
{agents_display}
""",
        llm_config=GPT_35_LLM_CONFIG,
        code_execution_config=False
    )
    return planner_agent
