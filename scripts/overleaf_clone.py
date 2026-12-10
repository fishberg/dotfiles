#!/usr/bin/env python

import subprocess
import re
import sys

if len(sys.argv) != 2:
    sys.exit(f'Usage: {sys.argv[0]} OVERLEAF_URL')

url = sys.argv[1]

match = re.match(r'^https://(?:www\.)?overleaf\.com/project/([a-f0-9]+)(?:[/?#].*)?$', url)

if not match:
    sys.exit('Invalid Overleaf project URL')

res = f'https://git.overleaf.com/{match.group(1)}'

subprocess.check_call(['git', 'clone', res])
