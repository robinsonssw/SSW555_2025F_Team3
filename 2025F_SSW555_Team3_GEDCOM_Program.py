"""
Course: 2025F SSW 555-WN Agile Methods for Software Development
Professor: Dr. Richard Ens
Team 3 GEDCOM Program
"""

#Code starts here

#0. user defined functions
def process_gedcom_file(gedcom_file):
    """
    This function will look at line in the read GEDCOM file and return the formated results
    :param gedcom_file: read GEDCOM file
    :return: a list of all GEDCOM lines formatted
    """
    parsed = []
    for content_line in gedcom_file:
        clean_line = content_line.strip()
        parsed.append("--> " + clean_line)
        parsed_line = process_gedcom_line(clean_line)
        parsed.append("<-- " + parsed_line)

    #return parsed data
    return parsed

def process_gedcom_line(gedcom_line):
    """
    This function will look at the line provided, validate the tag, and return a formatted line
    :param gedcom_line: GEDCOM line
    :return: a text string formatted
    """
    accepted_tags = ['INDI', 'NAME', 'SEX', 'BIRT', 'DEAT', 'FAMC',
                     'FAMS', 'FAM', 'MARR', 'HUSB', 'WIFE', 'CHIL',
                     'DIV', 'DATE', 'HEAD', 'TRLR', 'NOTE']

    validate_line = ''
    split_line = gedcom_line.split(' ', 2)
    split_line_length = len(split_line)

    if split_line_length > 2:
        if split_line[2] in accepted_tags:
            validated_tag = split_line[2]+'|Y|'
            validate_line = split_line[0]+'|'+validated_tag+split_line[1]
        elif split_line[1] in accepted_tags:
            validated_tag = split_line[1]+'|Y|'
            validate_line = split_line[0] + '|' + validated_tag + split_line[2]
        else:
            validated_tag = split_line[1]+'|N|'
            validate_line = split_line[0] + '|' + validated_tag + split_line[2]
    elif split_line[1] in accepted_tags:
        validated_tag = split_line[1] + '|Y|'
        validate_line = split_line[0] + '|' + validated_tag
    else:
        validated_tag = split_line[1] + '|N|'
        validate_line = split_line[0] + '|' + validated_tag


    #return validated line
    return validate_line


#1. Start of program with introduction and objective of the program
print("This is M2.B3: Assignment: Project 2 - GEDCOM data for SSW5555\nStudent: Robinson Arias")
print("Practice programming with GEDCOM data")
print("This program will read a GEDCOM file and output each line in the file in two ways.\n")

#2. Open, read, and set the content variable with the text in the GEDCOM file.
file = open("M1.B6.RobinsonArias.GEDCOM.ged", "r")
content = file.readlines()
file.close()

#3. Parse data in content
parsed_content = process_gedcom_file(content)

#4. Print results
for line in parsed_content:
    print(line)

#5. End of program
print("\nEnd of Program")

#Code ends here