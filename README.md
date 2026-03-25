# 🤖 Enterprise-Grade AI Summarization Microservice
### Architected for Google Cloud Platform (GCP) with Gemini 2.0/2.5 Flash

## 📖 Overview
This project is a high-performance, serverless AI agent designed to bridge the gap between massive datasets and actionable insights. Built by a **Mechanical Engineer** transitioning into **Business Analytics**, the system reflects a rigorous, "systems-first" approach to software architecture. 

The agent provides a RESTful API endpoint that utilizes the **Google Gemini 2.0/2.5 Flash** model to perform intelligent, context-aware text summarization with sub-second latency.

---

## 🏗️ Technical Architecture & Workflow
The deployment follows a professional DevOps lifecycle, ensuring that the code is portable, secure, and scalable.

### 1. The Application Layer (Python & FastAPI)
* **FastAPI Framework**: Chosen for its asynchronous capabilities (ASGI), allowing the agent to handle multiple concurrent requests without blocking.
* **Gemini 1.5/2.0 Integration**: Utilizes the `google-genai` SDK to communicate with Google's state-of-the-art Flash models, optimized for speed and high-token throughput.

### 2. The Containerization Strategy (Docker)
* **Lightweight Base**: Uses `python:3.10-slim` to reduce the attack surface and deployment time.
* **Multi-Step Blueprint**: The `Dockerfile` handles dependency installation, working directory isolation, and port mapping (Port 8080) to ensure the application runs identically in Cloud Run as it does locally.

### 3. The Cloud Infrastructure (GCP)
* **IAM & Security**: Implemented a "Least Privilege" security model. I manually configured Service Account permissions (`roles/logging.logWriter`, `roles/artifactregistry.admin`) via the GCloud CLI to solve complex authentication "handshake" issues between Cloud Build and Cloud Run.
* **Artifact Registry**: Serves as the private repository for the Docker images, providing a secure bridge between the build phase and the deployment phase.
* **Cloud Run (Serverless)**: The final hosting environment. It provides **Auto-scaling** (scaling to zero when idle to save costs) and **High Availability** across Google’s global infrastructure.

---

## 🛠️ The DevOps Toolchain
* **Language**: Python 3.11
* **API Engine**: FastAPI / Uvicorn
* **Container**: Docker
* **Cloud Build**: Serverless CI/CD for image creation
* **Cloud Run**: Managed Knative service for hosting
* **IAM**: Identity and Access Management for security

---

## 📂 Project Structure Explained
* `main.py`: The entry point of the application. It manages the API routing and handles the JSON request/response cycle.
* `agent.py`: The "Brain" of the project. It initializes the Gemini client and contains the prompt engineering logic used to generate summaries.
* `requirements.txt`: Defines the exact versions of libraries needed to prevent "dependency hell."
* `Dockerfile`: The manifest that turns the code into a portable container.

---

## 💻 How to Access the Agent (Command Prompt)

Once the service is live, it acts as a private "Brain" that you can call from any terminal in the world. Use the following command to test the endpoint:

### Using cURL (Windows/Mac/Linux)
Replace the text inside the `text` field with any long paragraph you wish to summarize.

```bash
curl -X POST "[https://summarizer-agent-852879654650.us-central1.run.app/ask](https://summarizer-agent-852879654650.us-central1.run.app/ask)" \
-H "Content-Type: application/json" \
-d "{\"text\": \"The Bengal Institute of Business Studies (BIBS) in Kolkata is a premier institution known for its MBA in Business Analytics and Data Science. As an engineering student transitioning into this field, I have focused on building scalable AI tools that help businesses turn complex data into simple, summarized reports for decision-makers.\"}"
