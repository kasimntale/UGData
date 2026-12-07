# GIS native library review

The optional GIS environments were inspected on Windows x64 with CPython 3.12.10 and Ubuntu x86-64 under WSL with CPython 3.12.3. Package wheel selection determines the native code that runs. Version checks were performed on both installations. Advisory and release-source checks were completed on December 6, 2026.

| Python package | Native runtime queried on both systems | UGData operation |
| --- | --- | --- |
| Shapely 2.2.0 | GEOS 3.14.1 | Polygon construction, validity, spatial index and predicates |
| PyProj 3.8.0 | PROJ 9.8.1 | CRS conversion and geodesic measurements |
| Pyogrio 0.13.0 | GDAL 3.12.4 with its own GEOS 3.14.1 and PROJ 9.8.1 | Writing a local GeoPackage using the explicit GPKG driver |

The version inventory came from the installed wrappers' runtime attributes (`shapely.geos_version_string`, `pyproj.proj_version_str`, `pyogrio.__gdal_version__` and `pyogrio.__gdal_geos_version__`). Calling `OSRGetPROJVersion` in Pyogrio's bundled GDAL library verified its separate PROJ version. GDAL driver registration was inspected with `GDALAllRegister` and `GDALGetDriverByName`. The base installation has no required GIS stack.

## Advisory findings

The NIST NVD 2.0 service was queried with `virtualMatchString=cpe:2.3:a:osgeo:<product>:<version>`. GDAL 3.12.4 returned seven version-range matches. Six HDF4/HDF-EOS advisories are CVE-2026-8084, CVE-2026-8086, CVE-2026-8087, CVE-2026-8088, CVE-2026-8212 and CVE-2026-8213. CVE-2026-49014 concerns the netCDF reader. On **both inspected wheels**, the GPKG driver was registered and all three queried reader names, `HDF4`, `HDF4Image` and `netCDF`, were absent. UGData's geographic input parser consumes byte-limited JSON from verified storage and does not dispatch incoming files to a GDAL driver. The reported driver paths were therefore unavailable in these configurations. [NVD version query](https://services.nvd.nist.gov/rest/json/cves/2.0?virtualMatchString=cpe%3A2.3%3Aa%3Aosgeo%3Agdal%3A3.12.4) · [GDAL security guidance](https://gdal.org/en/stable/user/security.html)

The same NVD queries returned zero records for GEOS 3.14.1 and PROJ 9.8.1 under those product names. All three projects' GitHub security indexes listed zero published maintainer advisories. The seven GDAL entries illustrate the limits of relying on those indexes alone. [GEOS NVD query](https://services.nvd.nist.gov/rest/json/cves/2.0?virtualMatchString=cpe%3A2.3%3Aa%3Aosgeo%3Ageos%3A3.14.1) · [PROJ NVD query](https://services.nvd.nist.gov/rest/json/cves/2.0?virtualMatchString=cpe%3A2.3%3Aa%3Aosgeo%3Aproj%3A9.8.1) · [GEOS advisories](https://github.com/libgeos/geos/security/advisories) · [PROJ advisories](https://github.com/OSGeo/PROJ/security/advisories) · [GDAL advisories](https://github.com/OSGeo/gdal/security/advisories)

Upstream GDAL maintains its latest release branch. Future wheel refreshes should repeat the version and driver inventory, the fixed-version advisory checks, polygon validation, coordinate operations and GeoPackage round-trip tests. GEOS continues to list its 3.14 branch in its release schedule. Newer PROJ releases are available. [GDAL maintenance policy](https://gdal.org/en/stable/download.html) · [GEOS release schedule](https://libgeos.org/usage/download/) · [PROJ release archive](https://proj.org/en/stable/download.html)

This assessment covers these three native components on the two installed builds. CPE results depend on accurate vendor/product naming, version-range indexing and public disclosure. Other wheel-provided libraries, system libraries, private advisories, additional driver plugins and differently compiled or macOS wheels remain outside that evidence. A Python package scan alone cannot resolve native library versions or driver availability.
