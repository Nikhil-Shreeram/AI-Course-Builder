# AI Course Builder - Backend

This directory contains the backend for the AI Course Builder application. It's a Django project that uses a powerful AI model to generate complete online courses on any topic, complete with lessons, exercises, and video resources.

---

## Tech Stack

- **Framework:** Django & Django REST Framework
- **Database:** MySQL (running in Docker)
- **Web Scraping:** `requests` & `BeautifulSoup4`
- **Search API:** [Serper.dev](https://serper.dev) for reliable search results
- **Video Scraping:** `yt-dlp`
- **AI Integration:** Google Gemini API
- **Containerization:** Docker & Docker Compose

---

## 🚀 Getting Started

This project is designed to be run with Docker, which handles all the setup and dependencies for you.

### Prerequisites

- **Docker Desktop:** You must have Docker Desktop installed and running on your system. You can download it from the [official Docker website](https://www.docker.com/products/docker-desktop/).

### Setup & Installation

1.  **Clone the Repository:**
    If you haven't already, clone this project to your local machine.

2.  **Configure Environment Variables:**
    The project is configured using the `docker-compose.yml` file in the root directory. Open this file and fill in the placeholder values in the `environment` section for the `web` service:

    - `DJANGO_SECRET_KEY`: Generate a new secret key for your project.
    - `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`: Set the credentials for your database.
    - `GOOGLE_API_KEY`: Get your free API key from [Google AI Studio](https://aistudio.google.com/app/apikey).
    - `SERPER_API_KEY`: Get your free API key from [serper.dev](https://serper.dev).

3.  **Build and Run the Containers:**
    Navigate to the **root directory** of the project (the one containing the `docker-compose.yml` file) in your terminal and run the following command:
    ```bash
    docker compose up --build
    ```
    This command will build the Docker images, start the Django and MySQL containers, and run the database migrations automatically.

### Running the Server

Your backend server will be running at `http://localhost:8000`. You can see the live logs in the terminal where you ran the `docker compose up` command.

---

## API Endpoints

The primary API endpoint for generating a course is:

- **`POST /api/v1/courses/generate/`**
  - **Description:** Kicks off the process of scraping content and generating a new course.
  - **Body (JSON):**
    ```json
    {
      "topic": "Your desired course topic"
    }
    ```

You can test this endpoint using a tool like Postman or the following `curl` command:

```bash
curl -X POST http://localhost:8000/api/v1/courses/generate/ -H "Content-Type: application/json" -d "{\"topic\": \"Learn Quantum Physics\"}"
```
