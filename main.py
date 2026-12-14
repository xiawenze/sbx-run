import os, sys, subprocess, traceback
os.chdir(os.path.dirname(os.path.abspath(__file__)))
log = open('run_out.log', 'w')
log.write('python: ' + sys.version.replace('\n', ' ') + '\n'); log.flush()
p = subprocess.Popen([sys.executable, '-u', 'app.py'], stdout=log, stderr=subprocess.STDOUT)
rc = p.wait()
log.write('\n=== app.py exited rc=%s ===\n' % rc); log.flush()
