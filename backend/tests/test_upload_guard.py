from app.services.upload_guard import sanitize_upload_filename, validate_upload_bytes


def test_sanitize_upload_filename_strips_traversal():
    assert sanitize_upload_filename("../../etc/sales.csv") == "sales.csv"
    assert sanitize_upload_filename("C:\\temp\\report.csv") == "report.csv"


def test_validate_upload_bytes_rejects_binary_and_oversized():
    ok, msg = validate_upload_bytes("bad.csv", b"a,b\x00\x01\x02")
    assert not ok and "Binary" in msg
    ok2, msg2 = validate_upload_bytes("big.csv", b"a" * 2048 * 1024, max_mb=1)
    assert not ok2 and "exceeds limit" in msg2
    ok3, _ = validate_upload_bytes("ok.csv", b"a,b\n1,2")
    assert ok3
