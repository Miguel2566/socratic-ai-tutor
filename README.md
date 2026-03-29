Socratic AI Tutor

A unique AI-powered educational assistant built with Python, Flask, and Docker. Unlike standard chatbots, this tutor follows the Socratic Method, guiding students to answers through logical questioning rather than direct solutions.
Key Features

    Socratic Pedagogy: Custom System Prompting that forces the AI to act as a mentor.

    Memory Integration: Uses Flask Sessions to maintain conversation context (state management).

    Production Ready: Fully containerized with Docker, following school project requirements.

    Modern UI: Clean, responsive interface built with Tailwind CSS.

    Secure: Environment variable management to protect sensitive API keys.

Project Structure

.
├── app.py              # Flask Backend and AI Logic
├── Dockerfile          # Container instructions
├── requirements.txt    # Python dependencies
├── .env.example        # Template for environment variables
├── .gitignore          # Keeps your secrets off GitHub
└── templates/
└── index.html      # Frontend UI and Chat Logic
Setup and Installation
1. Local Environment

Clone the repository and create your environment file:
git clone https://github.com/Miguel2566/socratic-ai-tutor.git
cd socratic-ai-tutor
cp .env.example .env

Edit the .env file and add your OPENAI_API_KEY.
2. Running with Python

pip install -r requirements.txt
python3 app.py
3. Running with Docker (Required for Project)

Build the image and run the container:
docker build -t socratic-tutor .
docker run -p 5000:5000 --env-file .env socratic-tutor
The app will be available at http://localhost:5000.
Technical Requirements Fulfilled

    Dockerfile: Located in the root directory.

    Environment Variables: All sensitive data (API_KEY, BASE_URL, PORT) is read via os.environ.

    Port Mapping: The application dynamically listens on the PORT variable provided by the environment.

    Urllib Implementation: Communication with the AI model is handled via Python's standard urllib library for maximum transparency.

How to use the Socratic Tutor

    Ask a question (e.g., "How does a car engine work?").

    Instead of a definition, the AI will ask you about fuel or movement.

    Keep answering the AI's questions to arrive at the solution yourself.
