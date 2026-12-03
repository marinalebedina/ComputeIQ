FROM apache/airflow:3.1.3

COPY --chown=airflow:root requirements-airflow.txt /opt/airflow/requirements-airflow.txt

RUN pip install --no-cache-dir \
    "apache-airflow==3.1.3" \
    -r /opt/airflow/requirements-airflow.txt \
    && pip check

ENV PYTHONPATH=/opt/airflow