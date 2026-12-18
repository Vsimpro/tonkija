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

def main( template_path : str ):
    # Load the template and map the values
    template = load_template( template_path )
     
    target_url     = template["source"]["url"]
    parsing_rules  = template.get( "parser",  None)
    actions_script = template.get( "actions", None )
    
    
    # Run the actions and get the html
    html = browser.open( 
        url      = target_url,
        actions  = actions_script,
        **template.get("configuration", {}) # dictionary unpack hack to pass .yml configs straight to the browser function
    )

    # Do the parsing
    track = parse_html( html, parsing_rules )["track"]
    print(f"[{__name__}] Vs1m is currently listening to: {track}")


if __name__ == "__main__":
    # Testing purposes
    main( "templates/demo.yml" )

