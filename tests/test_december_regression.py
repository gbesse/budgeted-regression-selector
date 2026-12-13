import unittest
from budgeted_regression_selector import run

class DecemberRegression(unittest.TestCase):
    def test_limit_returns_feasible_incumbent_without_claiming_optimality(self):
        data={'features':[{'id':'x','weight':5}],
              'tests':[{'id':'t','runtime_ms':1,'covers':['x']}],
              'budget_ms':1,'changed':['x']}
        first=run(dict(data,state_limit=1))
        self.assertTrue(first['feasible'])
        self.assertFalse(first['optimality_verified'])
        self.assertLessEqual(first['searched_states'],1)
        self.assertEqual(first['selected_tests'],[])
        full=run(data)
        self.assertTrue(full['optimality_verified'])
        self.assertEqual(full['selected_tests'],['t'])
