# energooptim_bot
An AI-powered Telegram bot that helps sales teams instantly generate personalized commercial proposals for the “EnergoOptim” data center energy optimization solution.
Instead of spending 2–3 hours writing a proposal for each client, a sales manager answers a short 6‑step questionnaire in Telegram. The bot calculates estimated energy savings and ROI, then uses the OpenAI API to generate a structured, business‑style proposal text based on an internal knowledge base about EnergoOptim.

## Key Features

- Conversational 6‑step questionnaire in Telegram (built with aiogram 3, an asynchronous Python framework for the Telegram Bot API[web:86]).
- Simple economics calculator for:
  - Monthly energy savings estimate.
  - Payback period (ROI in months).
- Text generation via OpenAI API using a curated EnergoOptim knowledge base.
- Proposals delivered directly in chat; optional download as a text file.
- Request logging to CSV for basic analytics and demo purposes.

## Tech Stack

- **Python 3.11**
- **aiogram 3** – modern async framework for Telegram bots[web:86]
- **OpenAI API** – LLM‑based text generation
- **python-dotenv** – environment configuration
- CSV file logging for lightweight persistence

## How It Works

1. The user starts the bot in Telegram and chooses “Create proposal”.
2. The bot asks 6 questions about the client’s data center (size, equipment, region, tariff, monthly electricity costs, main priority).
3. The calculator module estimates potential monthly savings and payback period.
4. The AI generator module sends the client profile and economic estimates to OpenAI along with the EnergoOptim knowledge base.
5. The model returns a ready‑to‑use commercial proposal with clear structure, value proposition and economics, which the bot sends back to the user and logs for later analysis.
