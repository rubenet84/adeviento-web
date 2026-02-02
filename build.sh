python3 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy ByPass
source .venv/Script/activate
pip install --upgrade pip
pip install -r requirements.txt
rm -rf public
reflex init
reflex export --frontend-only
rm -fr public
unzip frontend.zip -d public
rm -f frontend.zip
deactivate