import os


def get_spark():
    # https://stackoverflow.com/a/74703130
    if "spark" in globals() and "DATABRICKS_RUNTIME_VERSION" in os.environ:
        return globals()["spark"]
    else:
        from databricks.connect import DatabricksSession

        return DatabricksSession.builder.getOrCreate()


def main():
    spark = get_spark()
    df = spark.sql(
        """
        SELECT
          CONCAT(table_catalog, '.', table_schema, '.', table_name) AS `table`,
          last_altered,
          last_altered_by
        FROM
          system.information_schema.tables
        ORDER BY
          last_altered
        """
    )
    df.show()


if __name__ == "__main__":
    main()
