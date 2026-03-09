# Agent framework tutorial
A repository for for our agent framework learning group.

Here you will get some practical experience with the agent framework [autogen](https://microsoft.github.io/autogen/).

## Prerequisites

* Python 3.12
* [Marketplace](https://docs.marketplace.novo-genai.com/) API key. ([request access form](https://marketplace.novo-genai.com/request/v1/))

## Setup
Create a virtual environment (feel free to choose whichever tools you normally use)
```bash
virtualenv venv --python=python3.12
source venv/bin/activate
```
Install poetry 1.8.3
```bash
pip install poetry=="1.8.3"
```
Install the project and its dependencies
```bash
poetry install
```

You need to create a file called `OAI_CONFIG_LIST` and place it in the root. The contents of this file should be
```json
[
    {
        "model": "openai_gpt35_turbo_16k",
        "api_key": "<YOUR_MARKETPLACE_TOKEN>",
        "base_url": "https://marketplace.novo-genai.com/api/v1",
        "api_type": "openai"
    }
]
```
where `<YOUR_MARKETPLACE_TOKEN>` is replaced with the token you have been provisioned from AI marketplace.

## Guide to the repository
The `./af_tutorial` folder contains helper code that you do not need to modify but feel free to do so.


You should mainly worry about the notebooks inside `./tutorials`. This folder contains 3 notebooks with 
practical exercises and some coding work you need to do! 

Each notebook contains a description of the exercise and what you are meant to solve. In the end, there are some 
questions that you should try to answer.

There are three tutorial notebooks:
1. [01_simple_agent.ipynb](tutorials%2F01_simple_agent.ipynb): Very simple notebook to help you get acquainted with how agents are queried.
2. [02_agent_tools.ipynb](tutorials%2F02_agent_tools.ipynb): A core functionality of agents is their ability to use tools/functions. Here you will learn how an agent can query information from wikipedia to answer prompts.
3. [03_multi_agent.ipynb](tutorials%2F03_multi_agent.ipynb): Creating a multi-agent system. This is by far the most difficult exercise.


## Next learning group meeting
We will go through each exercise and discuss them. All members will get the chance to demo their solution to the last exercise. 