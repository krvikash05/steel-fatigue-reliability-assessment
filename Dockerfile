FROM python:3.12.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false \
    PORT=8501

WORKDIR /app
COPY requirements.txt ./
COPY deployment/requirements-runtime.txt deployment/requirements-runtime.txt
RUN python -m pip install --no-cache-dir -r requirements.txt && python -m pip check

COPY app_revised.py ./
COPY src/ src/
COPY data/ data/
COPY models/ models/
COPY deployment/ deployment/
COPY results/deployment/ results/deployment/
COPY results/final_model_selection/ results/final_model_selection/
RUN python -B deployment/smoke_test.py

USER 10001:10001
EXPOSE 8501
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s \
    CMD python -c "import os, urllib.request; urllib.request.urlopen('http://127.0.0.1:' + os.environ.get('PORT', '8501') + '/_stcore/health', timeout=4)"
CMD ["sh", "-c", "exec python -B -m streamlit run app_revised.py --server.address=0.0.0.0 --server.port=\"${PORT:-8501}\" --server.headless=true"]
