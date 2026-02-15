# Text Streaming Backend with Dynamic Provider Switching

## Problem Statement
Design and implement a backend service that exposes a text streaming endpoint
consumable by an application client. The system should handle unreliable inference
providers and dynamically switch between multiple providers during an active stream
based on runtime behavior such as errors or performance degradation.

---

## Solution Implemented
This project implements a text streaming backend using Python and FastAPI.

The backend exposes a streaming endpoint (`/stream`) that streams text responses
incrementally using Server-Sent Events (SSE). Multiple inference providers are
integrated (stubbed with fixed datasets), and the system dynamically switches
between providers during an active stream if a provider fails or becomes slow.

A simple chat-based frontend is included to demonstrate that the endpoint is
consumable by an application client.

---

## What the Solution Handles
- Streaming responses token-by-token
- Dynamic provider switching during an active stream
- Provider runtime failures
- Latency-based provider degradation
- Seamless continuation of response after provider switch
- Client disconnect handling
- Clean termination of streaming sessions
- System logs showing which provider is being used

---

## Inference Providers (Stubbed Dataset)
For simplicity, inference providers are implemented using fixed datasets.

Currently, both Provider A and Provider B contain hardcoded responses for **only one
supported question**:

## Architecture Overview
The overall flow of the system is as follows:

Client (Browser UI or API Client)  
→ Streaming API (`/stream`)  
→ Provider Manager  
→ Provider A / Provider B  

- The Provider Manager controls which provider is active
- Providers stream data incrementally
- On failure or delay, the system switches providers dynamically
- Provider switching is transparent to the client

## Tech Stack
- Python 
- FastAPI
- Uvicorn (ASGI server)
- Server-Sent Events (SSE)
- Async generators
- HTML, CSS, JavaScript (minimal frontend)

## How to Run the Project

### Step 1: Clone the repository
git clone <repository-url>
cd TEXT-STREAMING-SERVICE
### Step 2: Install dependencies
pip install -r requirements.txt
### Step 3: Start the server
uvicorn app.main:app --reload
## How to Use the Application
1. Open a browser and go to: http://localhost:8000
2. In the chat interface, type(what is microservice):
3. Click Send

You will see:
- The answer streamed live in the chat
- System messages indicating which provider is being used
- Dynamic provider switching if a provider fails
- Clean termination of the stream

---

## Design Considerations
- The service is stateless and suitable for horizontal scaling
- Provider switching ensures reliability and robustness
- Streaming ensures a better user experience for long-running responses
- The codebase is structured with clear separation of concerns

---

## Conclusion
This assignment demonstrates a robust backend design for streaming APIs with
dynamic inference provider switching. Although inference providers are stubbed
using fixed datasets, the architecture is extensible and can be easily adapted
to integrate real inference services in the future.