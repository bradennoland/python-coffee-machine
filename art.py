coffee_cup = r"""    
    (  )   (   )  )
     ) (   )  (  (
     ( )  (    ) )
     _____________
    <_____________> ___
    |             |/ _ \
    |               | | |
    |               |_| |
 ___|             |\___/
/    \___________/    \
\_____________________/
"""

banner = r"""         _______  _______  _______  ______     __   __  _______  ______    __    _  ___   __    _  _______             
        |       ||       ||       ||      |   |  |_|  ||       ||    _ |  |  |  | ||   | |  |  | ||       |            
        |    ___||   _   ||   _   ||  _    |  |       ||   _   ||   | ||  |   |_| ||   | |   |_| ||    ___|            
        |   | __ |  | |  ||  | |  || | |   |  |       ||  | |  ||   |_||_ |       ||   | |       ||   | __             
        |   ||  ||  |_|  ||  |_|  || |_|   |  |       ||  |_|  ||    __  ||  _    ||   | |  _    ||   ||  |            
        |   |_| ||       ||       ||       |  | ||_|| ||       ||   |  | || | |   ||   | | | |   ||   |_| |            
        |_______||_______||_______||______|   |_|   |_||_______||___|  |_||_|  |__||___| |_|  |__||_______|            
 _______  ___   __   __  _______    _______  _______  ______      _______  _______  _______  _______  _______  _______ 
|       ||   | |  |_|  ||       |  |       ||       ||    _ |    |       ||       ||       ||       ||       ||       |
|_     _||   | |       ||    ___|  |    ___||   _   ||   | ||    |       ||   _   ||    ___||    ___||    ___||    ___|
  |   |  |   | |       ||   |___   |   |___ |  | |  ||   |_||_   |       ||  | |  ||   |___ |   |___ |   |___ |   |___ 
  |   |  |   | |       ||    ___|  |    ___||  |_|  ||    __  |  |      _||  |_|  ||    ___||    ___||    ___||    ___|
  |   |  |   | | ||_|| ||   |___   |   |    |       ||   |  | |  |     |_ |       ||   |    |   |    |   |___ |   |___ 
  |___|  |___| |_|   |_||_______|  |___|    |_______||___|  |_|  |_______||_______||___|    |___|    |_______||_______|"""

espresso = r"""    
    &&&&$+++xxx+    
    &&&x.:::::+;    
    && :......;;    
    &+;::;+;;;+;    
    &Xx;;xXXX&x+    
     $&xX&&&&&;     
     ;;&&&&&$:+     
     +;::++::x      
      &XxxxX$&    """

latte = r"""
                    ++;;;;;;;;;;;;;;;;;+                    
                   +;;;;;;;;;;;;;;;;;;;;+                   
                   ;;;;;;;;;;;;;++++++++++xxXx              
                   ++;;;;;;++++++++++++xx   xxx             
                   +++++++xxxxxxxxxxxxxxx   xxx             
                   ++++++++xxxxxxxxxxxxxx  xxx              
                   +++++++xxxxxxxxxxxxxxx xxX               
                   +++++++xxxxxxxxxxxxxxx+xXX               
                   +++++++xxxxxxxxxxxxxxxxX$$$$$$           
                   +++++++xxxxxxxxXxxxxxx$$$$$$$$$          
                   +++++++xxxxxxxXXXxxxxX$$$$$$$$$          
                    ++++++xxxxxxxXXXxxxx$$$$$$$$            
                     x++++xxxxxxXXXXXXX$$$$$                
                        XxxxxxxXXXX$$$$ """

cappuccino = r"""        +++                       
                +++++++++;;++;+++                
               x+++++++++++++;+;++               
               x++++++++++++++++++               
               Xx+++++++++++++++++               
               Xx++x++++++++++++++               
                x++xxx+++++++++++                
                xxxxxxx++++++++++                
                xxxxxxx++++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxx+++++++++                
                xxxxxxxxx+++++++x                
              $$xxxxxxxxx++++++++                
               $X+++xxxxxx++++++                 
                    ++xxxxxxx """

"""Graveyard
    #Easy way to assign the values of the ingredients in the dictionary list to an integer
    espresso_ing = MENU["espresso"]["ingredients"]
    latte_ing = MENU["latte"]["ingredients"]
    cappuccino_ing = MENU["cappuccino"]["ingredients"]
#Check Espresso Variables
    if uChoice == "espresso":
        print(f"Espresso Ingredients: {espresso_ing}")
        for x in espresso_ing:
            print(espresso_ing[x])
            if int(x) <= resources[x]:
                print(f"The machines {resources[x]} is more than {x}")
#Check Latte Variables
    elif uChoice == "latte":
        print(f"Latte Ingredients: {latte_ing}")
        for x in latte_ing:
            print(latte_ing[x])
#Check Cappuccino Variables
    elif uChoice == "cappuccino":
        print(f"Cappuccino Ingredients: {cappuccino_ing}")
        for x in cappuccino_ing:
            print(cappuccino_ing[x])

    else:
        return "Error :O"
"""