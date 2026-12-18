from selectorlib import Extractor


# excessive commenting I know :D
def parse_html( html : str, parsing_rules : str ) -> dict | None:
    """
    Parses the HTML from the browser fetched site. 
    
    Args:
        html (str) : raw HTML string
        rule (str) : the YML parser ruleset extracted from the config
    
    Returns:
        dict : With the keys from the ruleset.
    """
    return Extractor( parsing_rules ).extract( html )