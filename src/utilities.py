from datetime import datetime

# Just generic printing helpers
def stamp():          return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def printl( string ): print( f"[{ stamp() }][{ __name__ }] " + string )