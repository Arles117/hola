import pytest
from app import create_app, db
import os
import tempfile

@pytest.fixture
def client():
    db_fd, db_path = tempfile.mkstemp(prefix="test_db_", suffix=".sqlite")
    test_config = {"DATABASE_URI": "sqlite:///" + db_path}
    app = create_app(test_config=test_config)
    app.config["TESTING"] = True

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
    os.close(db_fd)
    os.remove(db_path)
