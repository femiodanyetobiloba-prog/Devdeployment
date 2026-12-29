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
## Internship

This project was built during the remote [DevOps internship](https://www.skill-me-intern.in/internships/devops?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe DevOps internship](https://img.shields.io/static/v1?label=SkillMe&message=DevOps%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=4731)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=4731
