from rustwright.sync_api import *

import tor.manager as tor

from src.utilities       import *
from src.browser_actions import BrowserController


#
#   Implementation / Helpers
#

def run_actions( context : BrowserContext, url, actions = None ) -> str:
    """
    Take the scripted actions for the browser that were given in the .yml and iterate over them.
    Because BrowserController is initated, the html will always return at the very least "".
    
    Args:
        context (BrowserContext)        : The currently opened browser and its 'context'/instance. Type: rustwright.sync_api.BrowserContext
        url     (str)                   : Target URL to visit / begin actions from.
        actions (dict{ action : args }) : Actions as defined in the .yaml config. Each action has "action" key and "args" as value, args can be a string, another dict, or in future a list.
        
    Returns:
        str: the html of the page. 
    """
    
    controller = BrowserController( context ) 
 
    # No actions defined
    if actions == None:
            controller.goto( url )
            return controller.html
        
    for action in actions:
        controller.execute( action )
        
    return controller.html
    


#
#   Interface
#

def open( url : str, actions : dict | None = None, cookies : str | None = None, proxy : str | None = None, headless : bool = True, viewport : ViewportSize = { "width": 1920, "height": 1080 } ) -> str | None:
    """
    Uses rustwright to fetch the HTML from a given url.
    
    Args:
        url (str): The url to scrape
    
    Optional args:
        actions_script (yaml/dict): YAML ruleset to perform browser actions. See ./src/browser_actions.py
        cookies        (str):             Cookies to use
        proxy          (str):             Proxy to use
        headless       (bool):            Whether or not you want to use the browser as headless
        viewport       (ViewportSize):    By default it is { "width": 1920, "height": 1080 }. 
        
    Returns:
        str: the html of the page. 
    """
    html : str = None

    printl(f"[✈] Using Playwright to navigate to { url } ...")
    with sync_playwright() as p:
        
        # Open Browser
        browser = p.chromium.launch( 
            headless = headless,
            
            args  = [ 
                "--no-sandbox",                                       # --no-sandbox: required when running as root in the container. 
                "--no-startup-window",                                # Prevents duplicate windows on startup
                "--disable-dev-shm-usage",                            # --disable-dev-shm-usage: use /tmp instead of the small /dev/shm in containers.
                "--disable-features=HttpsFirstBalancedModeAutoEnable" # HttpsFirstBalancedModeAutoEnable: Allow chrome to navigate HTTP only.  
            ],
        )
        
        # In case of an error, close before raising exception 
        try:
            context = browser.new_context(
                viewport            = viewport,
                ignore_https_errors = True,
                proxy               = proxy                  if proxy   else None,
                extra_http_headers  = { "Cookie" : cookies } if cookies else None,
            )
            
            # Fetch the html of the page using actions. 
            html = run_actions( context, url, actions )
        
        finally:
            browser.close()
        
    # Done! 
    printl("[✓] Page loaded. ")
    return html


def open_through_tor( *args, **kwargs ) -> str | None:
    """
    Acts as a Tor wrapper for Open: 
    Uses rustwright to fetch the HTML from a given url through the Tor network.
    
    Args:
        *args, **kwargs : Forwarded to open().

    Returns:
        str | None : The HTML of the page, or None if all retries failed.
    """
    tor_manager = tor.Manager()

    return tor_manager.execute_function(
        open,
        *args,
        **{ **kwargs, "proxy" : { "server" : "socks5://127.0.0.1:9050" } },
    )