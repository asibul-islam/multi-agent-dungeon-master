# AI Dungeon Master

AI Dungeon Master is a rule-based multi-agent inspired text adventure system designed to explore core concepts behind agentic AI systems.

Instead of functioning as a simple chatbot, the project models:
- persistent world memory
- environment-aware reasoning
- inventory state management
- navigation systems
- conditional perception
- structured world representation
- action validation and rule checking

The long-term goal is to evolve this project into a true multi-agent storytelling system with autonomous NPCs, dynamic quests, memory-driven interactions, and LLM-powered narrative generation.

---

# Current Features

## Persistent Game State
- Save/load system using JSON
- Player progress persists between sessions

## Structured World Representation
- Locations modeled as structured objects
- Dynamic room descriptions
- Exits and environment metadata

## Inventory System
- Item collection
- Stateful items (e.g., lit torch)

## Navigation System
- Graph-based movement between locations
- Flexible movement command parsing

## Environment Constraints
- Dark environments affect perception
- Torch lighting changes visibility

## Rule-Based Action Processing
- Actions validated against current world state
- Context-aware responses

---

# Current Architecture

```text
Player Input
    ↓
Intent Parsing
    ↓
Game Master Logic
    ↓
World State Reasoning
    ↓
State Update
    ↓
Narrative Response
```

---

# Project Structure

```text
ai-dungeon-master/
│
├── data/
│   └── save_game.json
│
├── main.py
├── game_state.py
├── game_master.py
├── world.py
├── README.md
└── .gitignore
```

---

# Example Gameplay

```text
What do you want to do? look

Dust covers the cracked stone floor. Torn banners hang from the walls.
You see: torch.
Exits: Abandoned Castle Gate, Dark Corridor.
```

```text
What do you want to do? take torch

You picked up the torch.
```

```text
What do you want to do? turn on torch

You light the torch. Warm orange light fills the dark hall.
```

---

# Agentic AI Concepts Explored

This project gradually explores ideas commonly used in agentic systems:

- memory systems
- environment reasoning
- state synchronization
- action planning
- world modeling
- language normalization
- rule-based verification
- dynamic interaction systems

---

# Planned Features

- NPC memory system
- Multi-agent orchestration
- Dynamic quest generation
- LLM-powered storytelling
- NPC dialogue systems
- Autonomous NPC behavior
- Procedural world expansion
- Combat and decision systems
- Tool-using AI agents

---

# Technologies

- Python
- JSON persistence
- Rule-based action engine

Future:
- OpenAI API / local LLMs
- Vector memory
- Multi-agent orchestration
- FastAPI backend
- React frontend

---

# Purpose

This project is designed as both:
1. A learning platform for agentic AI architecture
2. A portfolio project demonstrating AI system design principles