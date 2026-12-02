//Commands used in Question A:
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

uv python install 3.13

cd pai-a1

uv venv --python 3.13

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.venv\Scripts\Activate.ps1

//Commands used in Question B:
uv pip install numpy pandas matplotlib
uv pip freeze > requirements.txt
python check_env.py
