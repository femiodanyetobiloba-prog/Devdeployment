# DevDeployment

This is a simple Flask application that I packaged using Docker.

## Tools Used

- Python
- Flask
- Docker
- Git

## How to Run the Application

Build the image:

```bash
docker build -t devdeployment .
```

Run the container:

```bash
docker run -d --name devapp -p 8000:8000 devdeployment
```

Open http://localhost:8000 in your browser.

## Application Routes

- / - Welcome page
- /notes - Displays notes
- /health - Checks the application status
