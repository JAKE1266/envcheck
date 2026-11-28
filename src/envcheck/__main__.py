"""支持 ``python -m envcheck`` 直接运行。"""

import sys

from envcheck.cli import main

if __name__ == "__main__":
    sys.exit(main())
