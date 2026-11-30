import math
from qgis.core import Qgis, QgsUnitTypes, QgsPointXY, QgsCoordinateReferenceSystem, QgsDistanceArea
from qgis.PyQt.QtCore import QCoreApplication

def tr(string):
    return QCoreApplication.translate('@default', string)

DISTANCE_LABELS = [tr("Kilometers"), tr("Meters"), tr("Centimeters"), tr("Miles"), tr('Yards'), tr("Feet"), tr("Inches"), tr("Nautical Miles")]

def conversionToMeters(units):
    if units == 0:  # Kilometers
        measureFactor = 1000.0
    elif units == 1:  # Meters
        measureFactor = 1.0
    elif units == 2:  # Centimeters
        measureFactor = QgsUnitTypes.fromUnitToUnitFactor(Qgis.DistanceUnit.Centimeters, Qgis.DistanceUnit.Meters)
    elif units == 3:  # Miles
        measureFactor = QgsUnitTypes.fromUnitToUnitFactor(Qgis.DistanceUnit.Miles, Qgis.DistanceUnit.Meters)
    elif units == 4:  # Yards
        measureFactor = QgsUnitTypes.fromUnitToUnitFactor(Qgis.DistanceUnit.Yards, Qgis.DistanceUnit.Meters)
    elif units == 5:  # Feet
        measureFactor = QgsUnitTypes.fromUnitToUnitFactor(Qgis.DistanceUnit.Feet, Qgis.DistanceUnit.Meters)
    elif units == 6:  # Inches
        measureFactor = QgsUnitTypes.fromUnitToUnitFactor(Qgis.DistanceUnit.Feet, Qgis.DistanceUnit.Meters) / 12.0
    elif units == 7:  # Nautical Miles
        measureFactor = QgsUnitTypes.fromUnitToUnitFactor(Qgis.DistanceUnit.NauticalMiles, Qgis.DistanceUnit.Meters)
    return measureFactor

epsg4326 = QgsCoordinateReferenceSystem("EPSG:4326")

nmToMeters = QgsUnitTypes.fromUnitToUnitFactor(Qgis.DistanceUnit.NauticalMiles, Qgis.DistanceUnit.Meters)
metersToFeet = QgsUnitTypes.fromUnitToUnitFactor(Qgis.DistanceUnit.Meters, Qgis.DistanceUnit.Feet)
degToMeters = nmToMeters * 60
metersToDeg = 1 / degToMeters

# vector addition of two XY points
def addPoints(a, b):
    return QgsPointXY(a.x() + b.x(), a.y() + b.y())

# vector difference of two XY points
def diffPoints(a, b):
    return QgsPointXY(a.x() - b.x(), a.y() - b.y())

# Return a vector having the given distance along a bearing, originating at the point `p`.
# The resulting vector is expressed in degree units, in a spherical projection
# and is adjusted for the latitude of its origin.
def projectBearing(p, distance, bearing):
    r = math.radians(bearing)
    d = distance * metersToDeg
    n = QgsPointXY(d * math.sin(r) / math.cos(math.radians(p.y())), d * math.cos(r))
    return n
