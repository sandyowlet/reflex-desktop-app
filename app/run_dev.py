from dotenv import load_dotenv
from reflex import constants
from reflex.reflex import _run


def run():
    _run(
        env=constants.Env.DEV,
        frontend=True,
        backend=True,
    )


if __name__ == "__main__":
    success = load_dotenv(".env.dev")
    if not success:
        raise ValueError("Failed to load .env.dev")
    run()
