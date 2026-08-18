from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _leer_python(carpeta):
    return {
        path: path.read_text(encoding="utf-8")
        for path in (ROOT / carpeta).glob("*.py")
        if path.name != "__init__.py"
    }


def test_servicios_no_dependen_de_entrada_salida_cli():
    servicios = _leer_python("services")

    for path, contenido in servicios.items():
        assert "input(" not in contenido, path
        assert "print(" not in contenido, path


def test_cli_no_importa_db_ni_modelos_directamente():
    cli = _leer_python("cli")

    for path, contenido in cli.items():
        assert "from extensions import db" not in contenido, path
        assert "import db" not in contenido, path
        assert "from models" not in contenido, path


def test_servicios_no_usan_sql_manual():
    servicios = _leer_python("services")
    patrones_prohibidos = ["db.session.execute", "text(", "SELECT ", "INSERT ", "UPDATE ", "DELETE "]

    for path, contenido in servicios.items():
        for patron in patrones_prohibidos:
            assert patron not in contenido, f"{path}: {patron}"


def test_migracion_inicial_existe_y_crea_tablas_principales():
    migraciones = list((ROOT / "migrations" / "versions").glob("*.py"))
    assert migraciones

    contenido = "\n".join(path.read_text(encoding="utf-8") for path in migraciones)
    assert "create_table('categorias'" in contenido
    assert "create_table('logros'" in contenido
    assert "create_table('historial'" in contenido


def test_documentacion_declara_decision_de_flask_sqlalchemy():
    contenido = (ROOT / "docs" / "architecture.md").read_text(encoding="utf-8")

    assert "Flask-SQLAlchemy" in contenido
    assert "Flask-Migrate" in contenido
    assert "SQLite" in contenido


def test_requirements_declara_dependencias_base():
    contenido = (ROOT / "requirements.txt").read_text(encoding="utf-8")

    assert "Flask==" in contenido
    assert "Flask-Migrate==" in contenido
    assert "Flask-SQLAlchemy==" in contenido
    assert "pytest==" in contenido
