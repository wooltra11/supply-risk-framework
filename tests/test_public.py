import unittest,json,subprocess
from pathlib import Path
from advanced import discover,convert_advanced,forecast
P=Path(__file__).resolve().parents[1]/'examples/synthetic_supply.xlsx'
class PublicTests(unittest.TestCase):
 def test_models(self):
  candidates=discover(P);self.assertEqual(len(candidates),3);checked=0
  for c in candidates:
   x=convert_advanced(P,c['sheet'],c['mode'],'2027-01-04',14)
   plant=x['openingPlant'];warehouse=x['openingWarehouse']
   for r,ref in zip(x['rows'],x['reference']):
    if plant is not None:
     plant+=r['production']-r['plantDemand']-r['shipment']+r['plantAdj'];self.assertEqual(plant,ref['plant']);checked+=1
    if warehouse is not None:
     warehouse+=r['receipt']-r['demand']+r['warehouseAdj'];self.assertEqual(warehouse,ref['warehouse']);checked+=1
   if c['mode']!='US':self.assertEqual(x['receiptCheck'],{'checked':14,'matched':14})
  self.assertEqual(checked,56)
 def test_forecast(self):
  a=forecast(P,'Forecast_Old','2027-01-04','2027-01-11');b=forecast(P,'Forecast_New','2027-01-04','2027-01-11');self.assertEqual(len(a),2);self.assertEqual([y['qty']-x['qty'] for x,y in zip(a,b)],[14,14])
 def test_wrong_mode(self):
  with self.assertRaises(ValueError):convert_advanced(P,'Domestic','MX','2027-01-04',14)
 def test_missing_day(self):
  with self.assertRaises(ValueError):convert_advanced(P,'Domestic','US','2027-01-04',15)
