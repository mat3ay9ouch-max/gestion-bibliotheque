import pytest 
  
  
@pytest.fixture 
def ressource(): 
    print("\n  [setup]    ouverture de la ressource") 
    yield "ressource" 
    print("  [teardown] fermeture de la ressource") 
  
  
def test_un(ressource): 
    print("  [test]     test_un utilise", ressource) 
  
  
@pytest.mark.xfail(reason="échec volontaire pour observer le teardown")
def test_deux_echoue(ressource): 
    print("  [test]     test_deux_echoue utilise", ressource) 
    assert False, "échec volontaire" 
    