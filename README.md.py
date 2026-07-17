# Mon-projet
projet python
def pgcd(a,b):
  if a>= b:
    m = a
    n = b
  else :
    m = b
    n = a
  r = m%n
  while r:
    m = n
    n = r
    r = m%n
  return r  
print(pgcd(5,3))
  
