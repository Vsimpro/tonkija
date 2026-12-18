import time, inspect

from rustwright.sync_api import *

from src.utilities import *


class BrowserController:
    def __init__( self, context : BrowserContext ):
        self.context = context
        
        self.timeout_ms : int = 60_000  # 1 minute, default timeout

        # Initialize 
        self.page = context.new_page()
        self.page.set_default_timeout(self.timeout_ms)
        self.page.set_default_navigation_timeout(self.timeout_ms)
        
        # map each "action" function into a dict with its name. 
        # Basically represents: { "function" : function } so we can call self.actions[ "function" ]()
        self.actions = dict(inspect.getmembers(self, inspect.ismethod))
        
    
    # Set/Get for self.html so it always returns the current page or empty string
    @property
    def html( self ) -> str: return self.page.content()


    #
    #   Actions and their functions
    #
    
    def goto( self, url : str ):
        self.page.goto( url )
        self.page.wait_for_load_state( "domcontentloaded" )


    def click( self, element : str ):
        self.page.locator( element ).click()


    def fill( self, values : dict ):
        selector = values["selector"]
        value    = values["value"]

        self.page.locator( selector ).fill( value )


    def wait( self, element : str ):
        self.page.locator( element ).wait_for( state="visible" )


    def sleep( self, values : dict ):
        sleep_timer = values[ "time" ]
        try:
            time.sleep( float(sleep_timer) )
            
        # This is a bit hacky, but because there could be an exception handler 
        # somewhere above in the abstraction (see: Tor manager in github.com/Vsimpro/forum-scrapers-public-deprecated)
        # We need to fail this hard so the user knows the actions template they've given is faulty.
        except ValueError:
            printl(f"Tried to sleep with the value: { sleep_timer }, that is type of { type(sleep_timer) }. It should be type of { int | float }")
            exit(2)
    
    
    def javascript( self, command : str ):
        self.page.evaluate( command )
            
            
    def close( self ):
        self.page.close()


    #
    #   Run the action as defined in the yaml
    #
    
    def execute( self, action : dict ):
        for function, args in action.items():
            action_function = self.actions.get( function )

            if action_function is None:
                printl(f"Tried to run an action: {function} but it was not found implemented in the library. Was this a typo?")

                exit(1)

            action_function( args )


    
        
