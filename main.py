import os, sys, subprocess, traceback
os.chdir(os.path.dirname(os.path.abspath(__file__)))
log = open('run_out.log', 'wb', buffering=0)
def w(s):
    log.write((s + '\n').encode())
w('=== main.py start ===')
w('python: ' + sys.version.replace('\n', ' '))
try:
    r = subprocess.run([sys.executable, '-u', 'app.py'], stdout=log, stderr=subprocess.STDOUT, timeout=180)
    w('=== app.py exited rc=%s ===' % r.returncode)
except subprocess.TimeoutExpired:
    w('=== app.py still running after 180s (OK) ===')
except Exception:
    w(traceback.format_exc())
