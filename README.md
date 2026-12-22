# DevOps Streamlit Demo

Simple Streamlit app for practicing Docker, ECR and ECS deployment.

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Run with Docker
    docker build -t streamlit-app .
    docker run -p 8501:8501 streamlit-app

Then open http://localhost:8501. The container listens on port 8501.
