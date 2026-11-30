import sys, traceback
def _hook(t, v, e):
    with open('migration-error.log', 'w', encoding='utf-8') as f:
        f.write(''.join(traceback.format_exception(t, v, e)))
sys.excepthook = _hook
exec(compile(open('migrate_431.py', encoding='utf-8').read(), 'migrate_431.py', 'exec'))
