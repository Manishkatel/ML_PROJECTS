# ML Model Deployment

A small Flask web app, a BMI calculator, set up the way a machine learning model would be deployed: served by
gunicorn in a Docker container, with Kubernetes deployment and service files.

## The app

[`app/app.py`](app/app.py) shows a form for weight (kg) and height (cm), checks that both are positive numbers and
returns BMI = weight / (height / 100)². The page is [`templates/bmi_calculator.html`](templates/bmi_calculator.html),
styled with PureCSS and [`static/index.css`](static/index.css).
