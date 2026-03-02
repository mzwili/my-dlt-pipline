import dlt
import requests


@dlt.source

# top‑level resource simplified version
def taxi_api_source():
    """A simple paginated source for the NYC taxi trip API."""
    @dlt.resource
    def trips():
        base_url = "https://us-central1-dlthub-analytics.cloudfunctions.net/data_engineering_zoomcamp_api"
        page = 1
        while True:
            resp = requests.get(base_url, params={"page": page})
            resp.raise_for_status()
            data = resp.json()
            if not data:
                break
            for record in data:
                yield record
            page += 1
    return trips()


pipeline = dlt.pipeline(
    pipeline_name="taxi_pipeline",
    destination="duckdb",
    refresh="drop_sources",
    progress="log",
)


if __name__ == "__main__":
    load_info = pipeline.run(taxi_api_source())
    print(load_info)  # noqa: T201
