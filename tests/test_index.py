def test_recent():
    from reviews.index import recent
    assert recent() == []
