from app import create_app
from cli.app_cli import ejecutar_cli


def main():
    app = create_app()
    with app.app_context():
        ejecutar_cli()


if __name__ == "__main__":
    main()
