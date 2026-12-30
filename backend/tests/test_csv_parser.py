import pytest
from app.services.csv_parser import parse_delimited_bytes


def test_parse_tsv_and_semicolon_csv():
    df_tsv = parse_delimited_bytes("data.tsv", b"region\trev\nNorth\t100\nSouth\t200")
    assert list(df_tsv.columns) == ["region", "rev"]
    assert len(df_tsv) == 2

    df_semi = parse_delimited_bytes("eu.csv", b"region;rev\nBerlin;300\nParis;400")
    assert list(df_semi.columns) == ["region", "rev"]
    assert df_semi["rev"].sum() == 700


def test_parse_rejects_bad_ext():
    with pytest.raises(ValueError, match="CSV and TSV"):
        parse_delimited_bytes("doc.pdf", b"%PDF")
