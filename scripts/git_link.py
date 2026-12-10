#!/usr/bin/env python

import subprocess
import shlex
import re
import sys

url = subprocess.check_output(['git', 'remote', 'get-url', 'origin']).decode('utf-8').strip()

SUPPORTED = ['github.com', 'gitlab.com', 'overleaf.com']
assert any(base in url for base in SUPPORTED)

# `https://git.overleaf.com/<project_id>`
# `https://<username>@git.overleaf.com/<project_id>`
if re.search(r'^https://(?:[^/]*@)?git\.overleaf\.com/',url):
    res = url
    res = re.sub(r'^https://(?:[^/]*@)?git\.overleaf\.com/',
                 'https://www.overleaf.com/project/',res)
    print(res)
    sys.exit(0)

# `git@github.com:fishberg/dotfiles.git`
if re.search(r'^git@',url):
    res = url
    res = re.sub(r':','/',res)
    res = re.sub(r'^git@','https://',res)
    res = re.sub(r'\.git$','',res)
    print(res)
    sys.exit(0)

# `https://github.com/fishberg/dotfiles.git`
if re.search(r'^https://',url):
    res = url
    res = re.sub(r'\.git$','',res)
    print(res)
    sys.exit(0)

sys.exit(1)
