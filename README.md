# Healthcare data lake · field masking experiment

I wanted to see what a field-by-field masking policy misses. The most useful example is a free-text note. The masker recognizes a field called `first_name`, but the same name inside an unfamiliar field can pass through unchanged.

**Use synthetic data only.** This reference project does not establish HIPAA compliance, Safe Harbor de-identification or production readiness.

## Run locally

From the repository root with Python 3.11:

~~~sh
python -m unittest discover -s tests -v
~~~

The [tests](tests/test_masking.py) use fabricated records and a test-only secret. They check consistent tokens, redaction, year extraction, invalid dates and the behavior of unknown fields. No cloud account is needed.

## What to inspect

- [Field masker](src/masking/pii_masker.py). Deterministic tokens allow joins but preserve linkability. ZIP prefixes are retained without population checks. Year extraction does not handle all age-related disclosure rules.
- [FHIR ingestion](src/glue_jobs/fhir_ingestion.py). An example AWS Glue job for reading paginated resources and writing to object storage.
- [Airflow orchestration](src/airflow/dags/healthcare_pipeline.py). A reference workflow that depends on infrastructure and services outside this repository.

Before testing any broader use, I would start with an explicit allowlist, quarantine unexpected fields, review nested records and free text, and require independent privacy review. The local checks cover individual fields only.

## Related Portfolio Systems

- [Real-Time Fintech Data Platform](https://github.com/Snehabankapalli/real-time-fintech-pipeline-kafka-spark-snowflake) — streaming platform for fintech (similar architecture, different compliance domain)
- [Data Engineering Observability Platform](https://github.com/Snehabankapalli/data-engineering-observability-platform) — monitoring layer that sits on top of platforms like this
- [Modern Data Platform Migration](https://github.com/Snehabankapalli/modern-data-platform-migration) — migration patterns used to build this stack
- [GenAI Data Engineering Portfolio](https://github.com/Snehabankapalli/genai-de-portfolio) — AI tooling for intelligent pipeline management

---

## Contributing

See [CONTRIBUTING.md](.github/CONTRIBUTING.md).

---

## License

MIT License — see [LICENSE](LICENSE) for details.
