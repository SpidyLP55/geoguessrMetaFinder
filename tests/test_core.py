import pytest
from metafinder.geo import haversine_km,score,spherical_geometric_median
def test_geo():
    assert haversine_km((0,0),(0,1))==pytest.approx(111.195,abs=.2)
    assert score(0)==5000
def test_median():
    lat,lon=spherical_geometric_median([(0,0),(0,1),(0,-1),(70,140)])
    assert abs(lat)<2 and abs(lon)<2
