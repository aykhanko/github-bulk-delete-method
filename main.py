import os
import sys

# Bootstrapper: Run scripts/script.py from project root
script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts', 'script.py')

if not os.path.exists(script_path):
    print('scripts/script.py not found!')
    sys.exit(1)

os.execv(sys.executable, [sys.executable, script_path] + sys.argv[1:])
