# ML Model Deployment

A small Flask web app, a BMI calculator, set up the way a machine learning model would be deployed: served by
gunicorn in a Docker container, with Kubernetes deployment and service files.

## The app

[`app/app.py`](app/app.py) shows a form for weight (kg) and height (cm), checks that both are positive numbers and
returns BMI = weight / (height / 100)². The page is [`templates/bmi_calculator.html`](templates/bmi_calculator.html),
styled with PureCSS and [`static/index.css`](static/index.css).

## Deployment files

- [`Dockerfile`](Dockerfile): `python:3-slim`, installs `requirements.txt` (Flask 3.0.1, gunicorn 21.2.0), runs as a
  non-root user and starts gunicorn on port 5000.
- [`.vscode/k8s/deployment.yaml`](.vscode/k8s/deployment.yaml): a Deployment with 3 replicas, CPU and memory requests
  and limits, and a volume for the app.
- [`.vscode/k8s/service.yaml`](.vscode/k8s/service.yaml): a Service that exposes the pods.
- `.vscode/launch.json` and `tasks.json`: VS Code tasks to build and debug the container.

## How to run

Locally:

```bash
pip install -r requirements.txt
python app/app.py
```

With Docker:

```bash
docker build -t bmi-app .
docker run -p 5000:5000 bmi-app
```

Then open http://localhost:5000.

## Folder structure

```
ML_Model_Deployment/
├── README.md
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── deploy-example.yaml
├── app/
│   └── app.py
├── templates/
│   └── bmi_calculator.html
├── static/
│   └── index.css
└── .vscode/
    ├── deploy-example.yaml
    ├── launch.json
    ├── tasks.json
    └── k8s/
        ├── deployment.yaml
        └── service.yaml
```

Originally developed in [model_deployment_project](https://github.com/Manishkatel/model_deployment_project).
