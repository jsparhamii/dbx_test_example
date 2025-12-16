"""
Unit tests for test_examples.py notebook.
"""

from dbx_test import NotebookTestFixture


class TestTestExamples.Py(NotebookTestFixture):
    """Test suite for test_examples.py notebook."""
    
    def run_setup(self):
        """Setup code runs before tests."""
        # Initialize test data
        self.test_data = spark.createDataFrame(
            [(1, "test1"), (2, "test2")],
            ["id", "value"]
        )
        self.test_data.createOrReplaceTempView("test_data")
    
    def test_example(self):
        """Example test case."""
        result = spark.sql("SELECT * FROM test_data")
        assert result.count() == 2, "Expected 2 rows in test data"
    
    def test_schema(self):
        """Test that schema is correct."""
        result = spark.sql("SELECT * FROM test_data")
        assert "id" in result.columns, "Expected 'id' column"
        assert "value" in result.columns, "Expected 'value' column"
    
    def test_data_quality(self):
        """Test data quality checks."""
        result = spark.sql("SELECT * FROM test_data WHERE id IS NULL")
        assert result.count() == 0, "Found null values in id column"
    
    def run_cleanup(self):
        """Cleanup runs after all tests."""
        spark.sql("DROP VIEW IF EXISTS test_data")


# Additional test fixtures can be added below
