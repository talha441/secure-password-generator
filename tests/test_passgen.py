import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from passgen import generate,passphrase
class T(unittest.TestCase):
 def test_len(self):self.assertEqual(len(generate(24)),24)
 def test_classes(self):
  p=generate(20);self.assertTrue(any(c.isdigit() for c in p))
 def test_phrase(self):self.assertEqual(passphrase(4).count('-'),3)
if __name__=='__main__':unittest.main()
