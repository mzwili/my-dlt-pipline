# Data Engineering Zoomcamp 2026: AI-Assisted Data Ingestion with dlt

This workspace was initialized for the **Open Library** pipeline example from the workshop.

## What has been configured for you

- A Python 3.13 virtual environment (`.venv`) has been created and activated via the MCP tools.
- `dlt[workspace]` and all required dependencies have been installed.
- A dlt MCP server configuration is present in `.vscode/mcp.json` so the AI assistant can access dlt docs and your pipeline metadata.
- The `dlt init dlthub:open_library duckdb` command was run, generating:
  - `open_library_pipeline.py` (initial scaffold)
  - `open_library-docs.yaml` with Open Library API documentation
  - `requirements.txt` with necessary packages


## Next steps (from the workshop instructions)

1. **Prompt the AI agent** to flesh out the source and endpoints.  Example prompt:

   ```text
   Please generate a REST API Source for Open Library API, as specified in @open_library-docs.yaml
   Start with endpoint(s) books and skip incremental loading for now.
   Place the code in open_library_pipeline.py and name the pipeline open_library_pipeline.
   If the file exists, use it as a starting point.
   Do not add or modify any other files.
   Use @dlt rest api as a tutorial.
   After adding the endpoints, allow the user to run the pipeline with python open_library_pipeline.py and await further instructions.
   ```

2. Run the pipeline:
   ```bash
   /home/mzwili/Documents/myCourses/DataEngineeringZoomcamp/my-dlt-pipline/.venv/bin/python open_library_pipeline.py
   ```
   (or simply `python open_library_pipeline.py` after activating the virtualenv)

3. Inspect the data with the dlt dashboard:
   ```bash
   /home/mzwili/Documents/myCourses/DataEngineeringZoomcamp/my-dlt-pipline/.venv/bin/python -m dlt pipeline open_library_pipeline show
   ```

4. Ask the assistant questions about your pipeline, explore schemas, or build visualizations as described in the workshop notes.


## Resources

- [dlt documentation](https://dlthub.com/docs)
- [Open Library workspace guide](https://dlthub.com/workspace/source/open-library)
- [dlt dashboard docs](https://dlthub.com/docs/general-usage/dashboard)
- [Marimo + dlt guide](https://dlthub.com/docs/general-usage/dataset-access/marimo)

Happy data engineering! 
