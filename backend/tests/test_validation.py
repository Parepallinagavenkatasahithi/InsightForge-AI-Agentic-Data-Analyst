import pytest
from app.services.dataset_service import DatasetService

def test_file_validation_extension():
    svc = DatasetService()
    valid, msg = svc.validate_file("data.txt", b"some content")
    assert not valid
    assert "Only CSV" in msg

def test_file_validation_empty():
    svc = DatasetService()
    valid, msg = svc.validate_file("empty.csv", b"")
    assert not valid
    assert "empty" in msg.lower()

def test_dataset_loading_duplicate_columns():
    svc = DatasetService()
    content = b"col1,col1,col2\n1,2,3\n4,5,6"
    dataset_id, df = svc.load_dataset("dup.csv", content)
    assert dataset_id is not None
    assert "col1" in df.columns
    assert "col1.1" in df.columns or "col1_1" in df.columns
