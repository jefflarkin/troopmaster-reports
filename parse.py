from tm_parser import Parser
import pprint

#initializing the parser automatically parses the file and stores
#the information in TmParser().scouts
parser = Parser(infile='/mnt/c/Users/jeffl/Downloads/IndividualHistoryReport-024215.PDF')


# Iterating on the parser yields scouts
for scout in parser:
    print('----------------------------------------------')
    print(f"{scout[1]['Data']['Name']:26}Date       Eagle Req")
    print('----------------------------------------------')
    ## do something with scout
    if "Merit Badges" in scout[1]['Advancement']:

        #sort merit badges by date ascending
        for badge, data in sorted(scout[1]['Advancement']['Merit Badges'].items(), 
                                    key=lambda x: x[1]['Date']):
            print(f"{badge:26}{data['Date']} {data['Eagle Required']}")
    print('----------------------------------------------')
    if "Merit Badge Requirements" in scout[1]['Advancement']:

        #sort merit badges by date ascending
        for badge, data in scout[1]['Advancement']['Merit Badge Requirements'].items():
            print(f"{badge:26}{data['Last Progress'] or "":10} {data['Eagle Required']}")
    print('----------------------------------------------')
