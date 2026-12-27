
import re
for f in ['code/02_event_study.py','code/03_ai_exposure.py','code/04_regression.py','code/05_descriptive_and_figures.py']:
    s=open(f).read()
    print('='*25,f)
    for line in s.split('\n'):
        if re.search(r'read_csv|to_csv|open\(|read_text|write_text|savefig|glob|exists', line):
            print('  ',line.strip())
