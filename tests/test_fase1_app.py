from extensions import db, migrate


def test_app_configura_sqlalchemy_y_migrate(app):
    assert app.config["TESTING"] is True
    assert db.session is not None
    assert migrate is not None


def test_tablas_principales_existen(app):
    inspector = db.inspect(db.engine)
    assert {"categorias", "logros", "historial"}.issubset(set(inspector.get_table_names()))
