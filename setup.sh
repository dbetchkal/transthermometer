#!/usr/bin/env bash
#

echo "This is the installer script for apt (Debian,Ubuntu) based platforms. Happy hunting!"

echo "curling uv install script"
curl -LsSf https://astral.sh/uv/install.sh | sh


echo "Running uv: $(uv --version)"

if [[ -f ./transthermometer_api/pyproject.toml ]]; then
	cd ./transthermometer_api
	uv run fastapi dev
else
	uv init --app ./transthermometer_api
	uv add fastapi --extra standard
	cd ./transthermometer_api
	uv run fastapi dev
fi