📌 Repository Mirror

AI-Powered GitHub Repository Evaluation System

🚀 Overview

Repository Mirror is an intelligent system that analyzes a public GitHub repository and generates a Score, Technical Summary, and Personalized Improvement Roadmap.
It acts as a virtual coding mentor, helping students understand how their projects appear to recruiters and how to improve them.

🎯 Problem Statement

Students often build projects on GitHub but lack feedback on:

Code quality

Structure

Documentation

Development consistency

Repository Mirror solves this by automatically evaluating repositories and providing honest, actionable feedback based entirely on real repository data.

⚙️ Features

Accepts any public GitHub repository URL

Analyzes:

Commit history

Language usage

Documentation presence

Generates:

Score (0–100)

Written summary

Personalized roadmap

FastAPI backend with clean modular design

Swagger UI for easy testing

🏗️ System Architecture
User → API → GitHub API → Analysis Engine → Score + Summary + Roadmap

🛠️ Tech Stack

Backend: Python, FastAPI

API Integration: GitHub REST API

Tools: Uvicorn, Requests

Environment: Python venv