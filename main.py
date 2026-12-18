import yaml

import src.browser as     browser
from   src.parser  import parse_html



#
#   Implementation
#

def load_template( template_path : str ) -> dict:
    with open( template_path, "r" ) as file:
        content = file.read()
        
    return yaml.safe_load( content )





#
#   the MAIN interface of Tonkija.
#

def main( template : yaml ):
    """
    Run a parsing task as defined in a "template."
    Each template should represent one parsing task/ one key piece of data to extract.

    load_template is given in this library, you must load the .yml into :yaml before hand and pass it to this function as YAML. 
    
    Args:
        template (YAML): The loaded YAML template that includes the possible actions, target, and browser configurations.
    
    Returns:
        parsed_data (any): returns what selectorlib parses from the HTML as per the parsing rules in the template. 
    """
     
    target_url     = template["source"]["url"]
    parsing_rules  = template.get( "parser",  None)
    actions_script = template.get( "actions", None )
    
    
    # Check if we go through the Tor network
    open_page = browser.open
    
    if template.get( "tor", False ):
        open_page = browser.open_through_tor

    
    # Run the actions and get the html
    html = open_page(
        url     = target_url,
        actions = actions_script,
        **template.get( "configuration", {} ),
    )

    # Do the parsing
    parsed_data = parse_html( html, parsing_rules )["data"]

    return parsed_data


if __name__ == "__main__":
    # Testing purposes
    template    = load_template( "templates/demo.yml" )
    parsed_data = main( template )

    print(f"[{__name__}] Parsed data: {parsed_data}")
        