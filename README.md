# DevDeployment

This is a simple Flask application that I packaged using Docker.

## Tools Used

- Python
- Flask
- Docker
- Git

## How to Run the Application

For first-time setup, create a .env file:

```bash
cp .env.example .env
```

Set your database password in .env.

Start both services:

```bash
docker compose up --build -d
```

Check the containers:

```bash
docker compose ps
```

Stop the services:

```bash
docker compose down
```

## Docker Compose Services

- app: Runs the Flask application.
- db: Runs PostgreSQL and stores notes using a named volume.

## Application Routes

- GET / - Welcome page
- GET /notes - Retrieve notes
- POST /notes - Save a note
- GET /health - Check application status

## Internship

This project was built during the remote [DevOps internship](https://www.skill-me-intern.in/internships/devops?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe DevOps internship](https://img.shields.io/static/v1?label=SkillMe&message=DevOps%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=4731)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=4731
