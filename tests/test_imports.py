def test_package_import():
    import transport_models

    assert transport_models.__version__ == "0.1.0"