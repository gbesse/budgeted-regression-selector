import unittest,itertools,random
from budgeted_regression_selector import run
class DomainTests(unittest.TestCase):
 def test_mandatory_obligation(self):
  r=run({'budget_ms':2,'features':[{'id':'x','weight':1}],'changed':['x'],'tests':[{'id':'must','runtime_ms':3,'covers':['x'],'mandatory':True}]});self.assertFalse(r['feasible'])
 def test_exact_subset_oracle(self):
  rng=random.Random(5)
  for _ in range(15):
   fs=[{'id':str(i),'weight':i+1} for i in range(5)];ts=[{'id':str(i),'runtime_ms':rng.randrange(1,5),'covers':[f['id'] for f in fs if rng.randrange(2)]} for i in range(7)];best=0
   for flags in itertools.product((0,1),repeat=len(ts)):
    chosen=[t for t,f in zip(ts,flags) if f]
    if sum(t['runtime_ms'] for t in chosen)<=8:best=max(best,sum(f['weight'] for f in fs if any(f['id'] in t['covers'] for t in chosen)))
   self.assertEqual(run({'budget_ms':8,'features':fs,'changed':[f['id'] for f in fs],'tests':ts})['covered_weight'],best)
 def test_unchanged_features_not_objective(self):
  r=run({'budget_ms':1,'features':[{'id':'changed','weight':1},{'id':'old','weight':100}],'changed':['changed'],'tests':[{'id':'old','runtime_ms':1,'covers':['old']},{'id':'new','runtime_ms':1,'covers':['changed']}]});self.assertEqual(r['selected_tests'],['new'])
 def test_overlap_not_double_counted(self):
  r=run({'budget_ms':2,'features':[{'id':'x','weight':2}],'changed':['x'],'tests':[{'id':s,'runtime_ms':1,'covers':['x']} for s in 'ab']});self.assertEqual(r['covered_weight'],2);self.assertEqual(r['runtime_ms'],1)
 def test_zero_budget_empty_choice(self):self.assertEqual(run({'budget_ms':0,'features':[],'changed':[],'tests':[]})['selected_tests'],[])

 def test_prerequisite_cannot_be_omitted_to_fit_budget(self):
  r=run({'budget_ms':4,'features':[{'id':'x','weight':1}],'changed':['x'],'tests':[{'id':'base','runtime_ms':5,'covers':[]},{'id':'check','runtime_ms':2,'covers':['x'],'requires':['base']}]});self.assertEqual(r['covered_weight'],0)
 def test_shared_setup_charged_once(self):
  r=run({'budget_ms':6,'setup_costs_ms':{'database':4},'features':[{'id':x,'weight':1} for x in 'ab'],'changed':['a','b'],'tests':[{'id':x,'runtime_ms':1,'covers':[x],'setups':['database']} for x in 'ab']});self.assertEqual(r['covered_weight'],2);self.assertEqual(r['runtime_ms'],6);self.assertEqual(r['selected_setups'],['database'])
 def test_dependency_cycle_rejected(self):
  with self.assertRaises(ValueError):run({'budget_ms':10,'features':[],'changed':[],'tests':[{'id':'a','runtime_ms':1,'covers':[],'requires':['b']},{'id':'b','runtime_ms':1,'covers':[],'requires':['a']}]})
