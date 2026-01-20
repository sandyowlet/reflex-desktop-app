set dotenv-load := true
set dotenv-filename := ".env.prod"
set dotenv-required := true

backend_host := env_var('REFLEX_BACKEND_HOST')
backend_port := env_var('REFLEX_BACKEND_PORT')

dev:
    uv run reflex run

build-frontend:
    @echo "Building with API_URL=http://{{backend_host}}:{{backend_port}}"
    API_URL="http://{{backend_host}}:{{backend_port}}" uv run reflex export --zip-dest-dir="dist" --frontend-only --env=prod --no-ssr
    rm -rf ./static
    unzip dist/frontend.zip -d ./static

build-backend:
    uv run pyinstaller build.spec -y --distpath=dist/app --workpath=dist/app/.build

build:
    @just build-frontend
    @just build-backend