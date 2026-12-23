from setuptools import setup, Extension
from os import environ, pathsep
from pathlib import Path

include_dirs = [
    str(Path(__file__).parent)
]
# pathsep, not ":" -- on Windows the separator is ";" and a bare ":" split would
# tear a drive letter off an absolute path ("C:\\include" -> ["C", "\\include"]).
include_dirs.extend(environ.get("INCLUDE_DIR", ".").split(pathsep))
setup_args = dict(
    ext_modules = [
        Extension('pylibgeohash',
                  sources=['pylibgeohash.c', 'geohash.c'],
                  include_dirs=include_dirs
                  )
    ]
)
setup(**setup_args)
