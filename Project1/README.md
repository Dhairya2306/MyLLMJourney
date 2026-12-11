# Project 1: Basic LLM Chatbot

A terminal-based chatbot built with Python that sends a user message to a language model through the OpenRouter API and displays the model's response.

This project is part of a practical LLM engineering learning path. It focuses on understanding the API flow and implementing each piece directly, without an LLM framework.

## Goals

- Learn how an LLM API request and response work.
- Send a message to a model through OpenRouter.
- Read user input and display the generated response in the terminal.
- Handle API credentials securely with environment variables.
- Inspect JSON responses, token usage, and available cost information.
- Experiment with model selection and generation settings.
- Learn basic error handling and streaming.

## Planned technology

- Python
- OpenRouter API
- Requests
- Python-dotenv
- JSON
- Git and GitHub

## Planned milestones

1. Understand the architecture and data flow.
2. Set up the project directory and Python virtual environment.
3. Configure an OpenRouter API key securely.
4. Read the relevant OpenRouter API documentation.
5. Send a first HTTP request to a model.
6. Inspect the raw JSON response.
7. Extract and display the generated text.
8. Accept dynamic user input and create a chatbot loop.
9. Experiment with prompts and generation parameters.
10. Add basic error handling and display available token usage and cost.
11. Implement streaming responses.
12. Refactor into reusable functions and complete the project documentation.

## Project scope

This chatbot will not store or send conversation history between requests. Each request will be treated independently. Conversation memory is planned for a later project.

## Setup and usage

Setup instructions and run commands will be added as the project is built and verified.

## Security

Never commit an API key or other secret to Git. The API key will be supplied through a local environment configuration, and secret files should be excluded from version control.

## Learning notes

Use this section to record observations about requests, responses, token usage, errors, and experiments as you work through the milestones.
