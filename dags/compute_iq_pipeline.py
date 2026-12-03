
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount


@dag(
    dag_id="compute_iq_pipeline",
    schedule="0 2 * * *",
    start_date=pendulum.datetime(
        2026, 11, 1, tz="America/Los_Angeles"
    ),
    catchup=False,
    tags=["compute_iq"],
)
def compute_iq_pipeline():

    @task(
        retries=2,
        retry_delay=timedelta(minutes=5)
    )
    def ingest_raw_data():
        from main import main
        main()

    run_dbt = DockerOperator(
        task_id="run_dbt",
        image="compute-iq-dbt:dev",
        command="run --project-dir /app --profiles-dir /app",
        docker_url="unix:///var/run/docker.sock",
        network_mode="compute-iq_default",
        mount_tmp_dir=False,
        auto_remove="success",
        environment={
            "DBT_HOST": "postgres",
            "DBT_PORT": "5432",
        },
        mounts=[Mount(
                source="/run/desktop/mnt/host/c/Users/maril/PycharmProjects/compute-iq/dbt_project",
                target="/app",
                type="bind",
            )
        ],
    )

    validate_data = DockerOperator(
        task_id = "validate_data",
        image = "compute-iq-dbt:dev",
        command="test --project-dir /app --profiles-dir /app",
        docker_url="unix:///var/run/docker.sock",
        network_mode="compute-iq_default",
        mount_tmp_dir=False,
        auto_remove="success",
        environment={
            "DBT_HOST": "postgres",
            "DBT_PORT": "5432",
        },
        mounts=[Mount(
            source="/run/desktop/mnt/host/c/Users/maril/PycharmProjects/compute-iq/dbt_project",
            target="/app",
            type="bind",
        )
        ],
    )

    @task
    def reconcile_billing():
        print("Reconciling billing records")

    ingest = ingest_raw_data()
    transform = run_dbt
    validate = validate_data
    reconcile = reconcile_billing()

    ingest >> transform >> validate >> reconcile


compute_iq_pipeline()
