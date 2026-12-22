import pytest 
  
  
@pytest.fixture 
def ressource(): 
    print("\n  [setup]    ouverture de la ressource") 
    yield "ressource" 
    print("  [teardown] fermeture de la ressource") 
  
  
def test_un(ressource): 
    print("  [test]     test_un utilise", ressource) 
  
  
def test_deux_echoue(ressource): 
    print("  [test]     test_deux_echoue utilise", ressource) 
    assert False, "échec volontaire" 
    