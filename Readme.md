# LightScope

Memory-augmented browser API for AI agents

LightScope is an open-source project that aims to improve how AI agents browse the web by introducing persistent memory, structured extraction, and stateful sessions.

---

## Problem

Current AI agents struggle with web browsing:

* They dump full HTML into the context window
* They forget information from previously visited pages
* They repeatedly visit the same websites
* Multi-step tasks become inconsistent

---

## Idea

LightScope moves memory outside the LLM context window.

Instead of sending entire pages to the model:

* Pages are processed and stored internally
* Only relevant information is retrieved when needed

---

## How It Works (Concept)

```
Agent → LightScope API → Browser → Page Processing → Memory → Retrieval → Agent
```

---

## Current Status

This project is in early development.

### Implemented

* API layer (FastAPI)
* Browser automation (Playwright)
* Basic navigation and interaction
* Structured DOM extraction

### In Progress

* Semantic memory engine
* Context retrieval system
* Session persistence (Redis)
* Safety layer for actions

---

## Planned Features

* Persistent sessions for agents
* Semantic memory across pages
* Query-based context retrieval
* Reduced context usage
* Multi-page reasoning support

---

## Getting Started

```
git clone https://github.com/varnit-dev01/lightscope
cd lightscope
pip install -r requirements.txt
playwright install chromium
uvicorn api.main:app --reload
```

API docs:

```
http://localhost:8080/docs
```

---

## Goal

To build a reliable browsing layer for AI agents that:

* reduces context overflow
* improves consistency
* enables memory across web sessions

---

## Note

LightScope is an experimental project focused on exploring how memory can improve agent-based web browsing. Features and architecture may evolve as development progresses.

---

## Contributing

Contributions are welcome. The project is still evolving.

---

## License

MIT
