"""envcheck —— 零依赖的 .env 环境变量文件校验命令行工具。

::

    from envcheck import audit, parse_env

    entries = parse_env(open(".env").read())
    report = audit(entries, required=["DB_HOST", "API_KEY"])
"""

from envcheck.core.audit import audit
from envcheck.core.parse import parse_env, read_env_file

__version__ = "1.0.1"

__all__ = ["audit", "parse_env", "read_env_file", "__version__"]
