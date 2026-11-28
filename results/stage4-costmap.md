# Stage 4 cost map: where the reading time goes

Machine `timmy-pc-windows` (Windows 10, Python 3.10.6), 2026-11-28 03:50 UTC. Sample: the first 50 of 14680 pages, 3875904 lines, 210 MB.

| Station | Seconds | Share | Per line (µs) | Whole file (min, projected) |
|---|---|---|---|---|
| read | 0.412 | 3.1% | 0.106 | 2.0 |
| unpack | 0.512 | 3.8% | 0.132 | 2.5 |
| check | 0.391 | 2.9% | 0.101 | 1.9 |
| split | 0.483 | 3.6% | 0.125 | 2.4 |
| parse | 8.730 | 65.1% | 2.252 | 42.7 |
| pack | 2.873 | 21.4% | 0.741 | 14.1 |
| **belt total** | 13.401 | 100% | 3.457 | **65.6** |

Line kinds in the sample: {"expression": 3609864, "name": 227897, "level": 1441, "declaration": 36701, "meta": 1}. Lines that missed the fast paths and needed the general JSON parser: 1593.

Projections scale the sample by bytes. The first pages may not be typical of the whole file (for example, more names early on).
