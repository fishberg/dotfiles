#!/usr/bin/env python

import subprocess
import re
import sys

if len(sys.argv) not in [2, 3]:
    sys.exit(f'Usage: {sys.argv[0]} OVERLEAF_URL [FOLDERNAME]')

url = sys.argv[1]

match = re.match(r'^https://(?:www\.)?overleaf\.com/project/([a-f0-9]+)(?:[/?#].*)?$', url)

if not match:
    sys.exit('Invalid Overleaf project URL')

res = f'https://git.overleaf.com/{match.group(1)}'

subprocess.check_call(['git', 'clone', res] + sys.argv[2:])
