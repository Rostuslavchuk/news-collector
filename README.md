# Real-Time News Collector

An asynchronous Python application that continuously collects live news from the [DiMap Live](https://dimap.live/) API, filters duplicate messages, validates and parses incoming data, and stores results in JSONL format.

## Features

- **Asynchronous data fetching** — continuously polls the API using `curl_cffi` and `asyncio`.
- **HTTP impersonation** — uses Chrome browser impersonation through `curl_cffi`.
- **Duplicate detection** — prevents processing duplicate messages using a `set`.
- **Producer-consumer architecture** — separates data collection from processing using `asyncio.Queue`.
- **Concurrent processing** — multiple workers process incoming messages independently.
- **Data validation** — parses and validates messages before saving.
- **Asynchronous file I/O** — uses `asyncio.to_thread()` to move blocking file operations to a separate thread.
- **JSONL storage** — appends each processed message as a separate JSON line.
- **Concurrency control** — uses `asyncio.Lock` to synchronize file writes.

## Architecture

```text
             DiMap Live API
                    |
                    v
              Async Fetcher
                    |
                    v
             Duplicate Filter
                    |
                    v
              asyncio.Queue
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Worker 1  Worker 2  Worker 3
          |         |         |
          +---------+---------+
                    |
                    v
              Data Parser
                    |
                    v
             Data Validation
                    |
                    v
              asyncio.Lock
                    |
                    v
                news.jsonl
```

## Project Structure

```text
.
├── main.py
├── fetcher.py
├── parser.py
├── news.jsonl
└── README.md
```

## Requirements

- Python 3.11+
- curl_cffi

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-name>
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

Install dependencies:

````bash
pip install -r requirements.txt``


## Usage

Run the application:

```bash
python main.py
````

The application continuously polls the API every 5 seconds, processes incoming messages, and appends validated records to `news.jsonl`.

## Output Format

Data is stored in JSON Lines (JSONL) format.

Each line represents one processed news message.

Example:

```json
{"channel": "example", "textPlain": "News message"}
{"channel": "example2", "textPlain": "Another news message"}
```

## Technologies

- Python
- asyncio
- curl_cffi
- asyncio.Queue
- Pydantic
- JSON / JSONL
