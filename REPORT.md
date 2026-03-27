# Lab 8 — Report

Paste your checkpoint evidence below. Add screenshots as image files in the repo and reference them with `![description](path)`.

## Task 1A — Bare agent

<!-- Paste the agent's response to "What is the agentic loop?" and "What labs are available in our LMS?" -->
The agentic loop is the fundamental cycle that an AI agent follows to accomplish
tasks autonomously. It typically consists of these stages:

 1 Perceive — Gather information from the environment (user input, tool outputs,
   files, APIs, sensors, etc.)
 2 Think/Reason — Process the information, plan next steps, and make decisions
   about what actions to take
 3 Act — Execute actions using available tools (file operations, web searches,
   code execution, API calls, sending messages, etc.)
 4 Observe/Reflect — Evaluate the results of actions, learn from outcomes, and
   determine if the goal is achieved or if another iteration is needed


 ┌─────────────┐
 │   Perceive  │
 └──────┬──────┘
        │
        ▼
 ┌─────────────┐
 │    Think    │
 └──────┬──────┘
        │
        ▼
 ┌─────────────┐
 │     Act     │
 └──────┬──────┘
        │
        ▼
 ┌─────────────┐
 │   Reflect   │───(loop back if needed)
 └─────────────┘


This loop repeats until the task is complete or a stopping condition is met.
It's what enables agents like nanobot to handle complex, multi-step tasks
autonomously rather than just responding to single prompts.


Based on the workspace, this is Lab 8 — The Agent is the Interface.

Available Tasks

Required (4 tasks)


 Task  Description
 ───────────────────────────────────────────────────────────────────────────
 1     Set Up the Agent — install nanobot, configure Qwen API, add MCP tools
 2     Deploy and Connect a Web Client — Dockerize nanobot + Flutter chat UI
 3     Give the Agent New Eyes — write log/trace MCP tools for observability
 4     Diagnose a Failure — investigate, schedule health checks, fix a bug.


Optional (1 task)


 Task  Description
 ─────────────────────────────────────────────────────────────────
 1     Add a Telegram Bot Client — same agent, different interface


System Architecture


 [Browser/Telegram] → [Nanobot Agent] → [LLM (Qwen)]
                            │
               ┌────────────┴────────────┐
               │                         │
         [LMS Tools]            [Observability Tools]
               │                         │
         [LMS Backend]            [Logs/Traces]
               │
          [Postgres]


Would you like me to open a specific task file for detailed instructions?


## Task 1B — Agent with LMS tools

<!-- Paste the agent's response to "What labs are available?" and "Describe the architecture of the LMS system" -->
Here are all the labs available in your LMS:


 #  Lab Title
 ──────────────────────────────────────────────────────────
 1  Lab 01 – Products, Architecture & Roles
 2  Lab 02 — Run, Fix, and Deploy a Backend Service
 3  Lab 03 — Backend API: Explore, Debug, Implement, Deploy
 4  Lab 04 — Testing, Front-end, and AI Agents
 5  Lab 05 — Data Pipeline and Analytics Dashboard
 6  Lab 06 — Build Your Own Agent
 7  Lab 07 — Build a Client with an AI Coding Agent
 8  Lab 08 — The Agent is the Interface (current)


You're currently working on Lab 08, which focuses on building nanobot as a
natural-language interface to the LMS backend.

Would you like me to check stats (pass rates, completion, top learners) for any
specific lab?


                            LMS System Architecture

High-Level Overview

The LMS is a containerized microservices platform that tracks learner progress
across programming labs. It combines a traditional web dashboard with an AI
agent interface.

--------------------------------------------------------------------------------

Core Components

1. Data Layer


 Component       Role
 ─────────────────────────────────────────────────────────────────────────────
 PostgreSQL      Stores learners, submissions, labs, tasks, and analytics data
 VictoriaLogs    Log storage (7-day retention)
 VictoriaTraces  Distributed trace storage (7-day retention)


2. Application Layer


 Component                Role
 ──────────────────────────────────────────────────────────────────────────────
 FastAPI Backend          REST API (/items, /learners, /interactions,
                          /analytics, /pipeline)
 OpenTelemetry Collector  Collects & forwards telemetry from services
 Qwen Code API            LLM proxy for AI agent access


3. Gateway Layer


 Component  Role
 ──────────────────────────────────────────────────────────────────────────────
 Caddy      Single entry point; reverse-proxies all traffic, serves static
            files, restricts admin routes to private IPs


4. Client Layer


 Client                     Access Path
 ──────────────────────────────────────
 React Dashboard            /
 Nanobot Agent (WebSocket)  /ws/chat
 Flutter Web UI             /flutter
 Telegram Bot (optional)    External


--------------------------------------------------------------------------------

Data Flow


 User → Caddy → Backend → PostgreSQL
               ↓
          OTel Collector → VictoriaLogs/Traces
               ↓
          Nanobot (via MCP tools)


--------------------------------------------------------------------------------

Key Design Patterns

 • Single entry point (Caddy) for security & routing
 • Service isolation via Docker network (lms-network)
 • Observability built-in (logs, traces, correlation)
 • Agent-as-interface (Nanobot queries LMS + observability via MCP tools)

This architecture supports both traditional UI interactions and natural-language
AI queries like "Which lab has the lowest pass rate?" or "Any errors in the last
hour?"


## Task 1C — Skill prompt

<!-- Paste the agent's response to "Show me the scores" (without specifying a lab) -->

                             📊 LMS Scores Overview

Completion Rates by Lab


 Lab     Completion Rate  Passed / Total
 ───────────────────────────────────────
 Lab 01  100.0% ✅        258 / 258
 Lab 02  89.1%            131 / 147
 Lab 03  89.7%            156 / 174
 Lab 04  96.7%            238 / 246
 Lab 05  98.4%            246 / 250
 Lab 06  98.4%            241 / 245
 Lab 07  99.6% ✅         236 / 237
 Lab 08  0.0%             0 / 0 (new)


--------------------------------------------------------------------------------

Average Scores by Lab


 Lab     Avg Score Range  Toughest Task
 ─────────────────────────────────────────────────────────────────
 Lab 01  20.0% – 84.3%    Optional: Plan skill development (20.0%)
 Lab 02  0.0% – 67.9%     Optional 2: Make VM a proxy (0.0%) ⚠️
 Lab 03  43.9% – 66.4%    Task 4: Deploy to hardened VM (43.9%)
 Lab 04  33.8% – 68.8%    Optional 1: CI/CD (33.8%)
 Lab 05  57.2% – 74.1%    Optional 1: Grafana Dashboard (57.2%)
 Lab 06  42.8% – 73.6%    Task 3: The System Agent (42.8%)
 Lab 07  58.9% – 76.9%    Task 3: Intent-Based NL Routing (58.9%)
 Lab 08  —                No submissions yet


--------------------------------------------------------------------------------

📈 Key Insights

 • Highest completion: Lab 01 (100%), Lab 07 (99.6%)
 • Lowest completion: Lab 02 (89.1%), Lab 03 (89.7%)
 • Most attempted task: Lab 06 Task 3 (2,053 attempts, 42.8% avg)
 • Best performing lab: Lab 05 & 07 (high completion + solid scores)

Want details on a specific lab (top learners, group performance, timeline)?


## Task 2A — Deployed agent

<!-- Paste a short nanobot startup log excerpt showing the gateway started inside Docker -->

nanobot-1  | 2026-03-27 14:22:39.188 | DEBUG    | nanobot.agent.tools.mcp:connect_mcp_servers:162 - MCP: registered tool 'mcp_lms_lms_completion_rate' from server 'lms'
nanobot-1  | 2026-03-27 14:22:39.188 | DEBUG    | nanobot.agent.tools.mcp:connect_mcp_servers:162 - MCP: registered tool 'mcp_lms_lms_sync_pipeline' from server 'lms'
nanobot-1  | 2026-03-27 14:22:39.188 | INFO     | nanobot.agent.tools.mcp:connect_mcp_servers:182 - MCP server 'lms': connected, 9 tools registered
nanobot-1  | 2026-03-27 14:22:39.188 | INFO     | nanobot.agent.loop:run:260 - Agent loop started


## Task 2B — Web client

<!-- Screenshot of a conversation with the agent in the Flutter web app -->

<img width="944" height="1063" alt="image" src="https://github.com/user-attachments/assets/b8aea840-b985-4fa5-b9f0-4b9d91a9578e" />


## Task 3A — Structured logging

<!-- Paste happy-path and error-path log excerpts, VictoriaLogs query screenshot -->

## Task 3B — Traces

<!-- Screenshots: healthy trace span hierarchy, error trace -->

## Task 3C — Observability MCP tools

<!-- Paste agent responses to "any errors in the last hour?" under normal and failure conditions -->

## Task 4A — Multi-step investigation

<!-- Paste the agent's response to "What went wrong?" showing chained log + trace investigation -->

## Task 4B — Proactive health check

<!-- Screenshot or transcript of the proactive health report that appears in the Flutter chat -->

## Task 4C — Bug fix and recovery

<!-- 1. Root cause identified
     2. Code fix (diff or description)
     3. Post-fix response to "What went wrong?" showing the real underlying failure
     4. Healthy follow-up report or transcript after recovery -->
