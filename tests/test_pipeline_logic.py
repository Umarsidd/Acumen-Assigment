import pytest
from unittest.mock import MagicMock, patch
import sys
import os

# Add paths
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'pipeline-service'))

# Mock dlt and sqlalchemy before importing main
sys.modules['dlt'] = MagicMock()
sys.modules['sqlalchemy'] = MagicMock()
sys.modules['sqlalchemy.orm'] = MagicMock()
sys.modules['database'] = MagicMock()

# Setup dlt.resource to be a pass-through decorator
def resource_decorator(*args, **kwargs):
    def decorator(f):
        return f
    return decorator

sys.modules['dlt'].resource.side_effect = resource_decorator

# Now import
from services import ingestion

def test_flask_customer_source_logic():
    """
    Verifies that the source generator yields data from the API.
    """
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "data": [{"id": 1, "name": "Test"}],
        "total": 1,
        "page": 1,
        "limit": 10
    }
    
    with patch('requests.get', return_value=mock_response) as mock_get:
        # Run the generator
        gen = ingestion.flask_customer_source()
        data = next(gen)
        
        # Assertions
        assert data == [{"id": 1, "name": "Test"}]
        mock_get.assert_called()

def test_run_ingestion_logic():
    """
    Verifies that the run_ingestion function configures the pipeline and runs it.
    """
    mock_pipeline = MagicMock()
    ingestion.dlt.pipeline.return_value = mock_pipeline
    
    ingestion.run_ingestion()
    
    ingestion.dlt.pipeline.assert_called_with(
        pipeline_name="customer_ingestion",
        destination="postgres",
        dataset_name="public",
        credentials=os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost:5432/customer_db")
    )
    mock_pipeline.run.assert_called()
