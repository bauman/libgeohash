[![C/C++ CI](https://github.com/bauman/libgeohash/actions/workflows/ccpp.yml/badge.svg?branch=master)](https://github.com/bauman/libgeohash/actions/workflows/ccpp.yml)
[![Windows Wheels](https://github.com/bauman/libgeohash/actions/workflows/python-build_windows.yml/badge.svg?branch=master)](https://github.com/bauman/libgeohash/actions/workflows/python-build_windows.yml)
[![Release to PyPI](https://github.com/bauman/libgeohash/actions/workflows/release.yml/badge.svg)](https://github.com/bauman/libgeohash/actions/workflows/release.yml)
[![PyPI](https://img.shields.io/pypi/v/pylibgeohash.svg)](https://pypi.org/project/pylibgeohash/)

libgeohash
==========

-------------------

A library used for encoding/decoding geohashes.

libgeohash was originally developed by Derek Smith @ simplegeo as a BSD licensed reference implementation for the Public Domain [Geohash algorithm](https://en.wikipedia.org/wiki/Geohash) invented in 2008 by Gustavo Niemeyer 

pylibgeohash has been added under the same license as the original 

To use libgeohash just run 
```
cmake .
make
```

to build and test the python wrapper
```
   pip3 install build pytest
   python3 -m build
   pip3 install dist/pylibgeohash*.whl
   pytest test_pygeohash_module.py
```



### Installation

```
pip install pylibgeohash
```

Requires Python 3.9+. Prebuilt wheels are published for CPython 3.9 through 3.14
(including the 3.14 free-threaded build) on:

| Platform                  | x86_64 / AMD64 | aarch64 / arm64 |
|---------------------------|----------------|-----------------|
| Linux (glibc / manylinux) | yes            | yes             |
| Linux (musl / Alpine)     | yes            | yes             |
| macOS                     | yes            | yes             |
| Windows                   | yes            | yes             |

A source distribution is also published, so platforms without a wheel (BSD,
PyPy, older or newer interpreters) can build from source given a C compiler.


### Encode

c
```
char* hash =  geohash_encode(double lat, double lng, int precision);
<do stuff>
free(hash);
```

python 

```python
import pylibgeohash as geohash
hash = geohash.geohash_encode(lat, lon, precision)

```

Takes in latitude and longitude with a desired precision and returns the correct hash value. If
precision < 1 or precision > 12, a default value of 6 will be used.

### Decode
c
```
GeoCoord coord = geohash_decode(char* hash);
coord.latitude;
coord.longitude;
```

python 
```python
import pylibgeohash as geohash
coord = geohash.geohash_decode("ezs42")
coord["latitude"] 
coord["longitude"]
```
Produces an allocated GeoCoord structure which contains the latitude and longitude that was decoded from
the geohash. A GeoCoord also provides the bounding box for the geohash (north, east, south, west).

### Neighbors
c
```
char** geohash_neighbors(char* hash);
neighbors[0];
```

python 
```python
neighbors = pylibgeohash.neighbors(str_hash)
neighbors[0]
```

Uses the bounding box declared at hash and calculates the 8 neighboring boxes. An example is show below.

+ ezefx ezs48 ezs49
+ ezefr ezs42 ezs43
+ ezefp ezs40 ezs41

The value returned is an array of char* with length of 8. The neighboring positions of values are shown 
below with each box representing the index of the array.

+ 7 0 1
+ 6 * 2
+ 5 4 3


### Releasing

Releases are published to PyPI by GitHub Actions
([`release.yml`](.github/workflows/release.yml)) and are driven by version tags.
To cut a release, bump `version` in `pyproject.toml`, commit it, then:

```
git tag v0.2.4
git push origin v0.2.4
```

The workflow builds all eight wheel targets plus the sdist, verifies the sdist
compiles and imports, and uploads everything to PyPI in one go. The tag must
match the version in `pyproject.toml` or the run fails before building.

Uploads use [Trusted Publishing](https://docs.pypi.org/trusted-publishers/), so
no PyPI API token is stored in this repository; the job mints a short-lived
OIDC token instead. Running the workflow via *workflow_dispatch* on a branch
builds every artifact without publishing, which is a useful dry run.

### Similar works 
| reponame       | license             | codebase                   | install                      | link                                   |
|----------------|---------------------|----------------------------|------------------------------|----------------------------------------|
| pygeohash      | AGPL                | pure python                | `pip install pygeohash`      | https://github.com/wdm0006/pygeohash   |
| Geohash        | AGPL                | pure python                | `pip install geohash`        | https://github.com/vinsci/geohash/     |
| geohash2       | AGPL                | pure python                | `pip install geohash2`       | https://github.com/DBarthe/geohash     |
| python-geohash | Apache2 & MIT & BSD | python & c++               | `pip install python-geohash` | https://github.com/hkwi/python-geohash |
| libgeohash     | MIT                 | pure python                | `pip install libgeohash`     | https://github.com/bashhike/libgeohash |
| geohashcx      | GPLv3               | python + ffi to static bin | `pip install geohashcx`      | https://github.com/aldnav/geohash      |
| pylibgeohash   | BSD                 | c                          | `pip install pylibgeohash`   | https://github.com/bauman/libgeohash   |
