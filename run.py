#!/usr/bin/env python3

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import Application

if __name__ == '__main__':
    app = Application()
    sys.exit(app.run())
